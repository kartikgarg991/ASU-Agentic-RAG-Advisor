import json
import os
import time
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone, ServerlessSpec

load_dotenv()

# ─── Load ASU scraped data ───────────────────────────────────────────────────
with open("asu_catalog_data.json", "r") as f:
    raw_data = json.load(f)

# Filtering: 50 words se kam wale pages useless hote hai
raw_data = [d for d in raw_data if d.get("word_count", 0) > 50]
print(f"✅ Loaded {len(raw_data)} valid sources for ASU")

# ─── Optimized Chunking for Course Catalogs ──────────────────────────────────
splitter = RecursiveCharacterTextSplitter(
    chunk_size=800, 
    chunk_overlap=150,
    separators=["\n\n", "\n", ". ", " "]
)

docs = []
for source in raw_data:
    chunks = splitter.create_documents(
        texts=[source["content"]],
        metadatas=[{
            "url": source["url"],
            "label": source["label"], # e.g., "CSE 310 Description"
            "type": source["type"],   # e.g., "Course", "Policy", or "Major Map"
            "source_text": source["label"] # Helpful for LLM citations later
        }]
    )
    docs.extend(chunks)

print(f"✅ Total chunks created: {len(docs)}")

# ─── Embeddings ─────────────────────────────────────────────────────────────
print("⏳ Loading embedding model...")
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)
print("✅ Embedding model loaded")

# ─── Pinecone Setup ──────────────────────────────────────────────────────────
pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))

# Naya index name for ASU to avoid confusion
index_name = "asu-catalog"

if index_name in pc.list_indexes().names():
    pc.delete_index(index_name)
    print(f"🗑️ Deleted old index '{index_name}'")
    time.sleep(5)

pc.create_index(
    name=index_name,
    dimension=768,
    metric="cosine",
    spec=ServerlessSpec(cloud="aws", region="us-east-1")
)
print(f"✅ Pinecone index '{index_name}' created")

index = pc.Index(index_name)
vectorstore = PineconeVectorStore(
    index=index,
    embedding=embeddings
)

# ─── Batched Upload ──────────────────────────────────────────────────────────
BATCH_SIZE = 100
total = len(docs)
print(f"\n🚀 Starting upload: {total} chunks")

for i in range(0, total, BATCH_SIZE):
    batch = docs[i:i + BATCH_SIZE]
    try:
        vectorstore.add_documents(batch)
        print(f"✅ Uploaded {min(i+BATCH_SIZE, total)}/{total}")
    except Exception as e:
        print(f"❌ Error at batch {i}: {e}. Retrying...")
        time.sleep(10)
        vectorstore.add_documents(batch)

print("\n✅ ASU Ingestion complete!")