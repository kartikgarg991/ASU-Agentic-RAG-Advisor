# import os
# import re
# from dotenv import load_dotenv
# from langchain_huggingface import HuggingFaceEmbeddings
# from langchain_pinecone import PineconeVectorStore
# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_core.prompts import PromptTemplate
# from langchain_core.runnables import RunnablePassthrough
# from langchain_core.output_parsers import StrOutputParser
# from pinecone import Pinecone

# load_dotenv()

# # ─── Embeddings ─────────────────────────────────────────────
# print("⏳ Loading embedding model...")
# embeddings = HuggingFaceEmbeddings(
#     model_name="sentence-transformers/all-mpnet-base-v2"
# )
# print("✅ Embedding model loaded")

# # ─── Pinecone (Point to ASU Index) ───────────────────────────────────────────
# pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
# index = pc.Index("asu-catalog") 
# vectorstore = PineconeVectorStore(index=index, embedding=embeddings)
# retriever = vectorstore.as_retriever(
#     search_type="similarity",
#     search_kwargs={"k": 8}
# )

# # ─── Gemini LLM  ────────────────────────────────
# llm = ChatGoogleGenerativeAI(
#     model="gemini-2.5-flash", 
#     google_api_key=os.getenv("GEMINI_API_KEY"),
#     temperature=0.1
# )

# # ─── Prompt (Updated for ASU & Assessment Rules) ─────────────────────────────
# SYSTEM_PROMPT = """You are a strict ASU Academic Advisor.
# You ONLY use the retrieved catalog context below to answer questions.
# STRICT RULE: If the answer is NOT in the context, say:
# "I don't have that information in the provided catalog/policies. Please check with your academic advisor."

# REQUIRED FORMAT:
# - Decision: [Clear Answer]
# - Evidence: [Explain using prerequisites or policy rules from context]
# - Citations: [Source Label and URL]
# - Next Step: [What the student should do next]

# RETRIEVED CONTEXT:
# {context}

# STUDENT QUERY:
# {question}

# YOUR RESPONSE:"""

# prompt = PromptTemplate(
#     input_variables=["context", "question"],
#     template=SYSTEM_PROMPT
# )

# # ─── Helper Functions (ASU Logic) ────────────────────────────────────────────
# def format_docs(docs):
#     formatted = []
#     for i, doc in enumerate(docs):
#         label = doc.metadata.get("label", "ASU Catalog")
#         url = doc.metadata.get("url", "N/A")
#         formatted.append(
#             f"[Chunk {i+1}] Source: {label} | URL: {url}\n{doc.page_content}"
#         )
#     return "\n\n---\n\n".join(formatted)

# def extract_asu_course_numbers(query: str) -> list[str]:
#     """Extract ASU course codes like CSE 310, MAT 243."""
#     pattern = r'\b[A-Z]{2,4}\s?\d{3}\b'
#     return re.findall(pattern, query.upper())

# def get_relevant_docs(query: str) -> list:
#     seen = set()
#     all_docs = []
#     def add_docs(docs):
#         for doc in docs:
#             key = hash(doc.page_content)
#             if key not in seen:
#                 seen.add(key)
#                 all_docs.append(doc)

#     # 1. Natural Query Search
#     add_docs(retriever.invoke(query))

#     # 2. Keyword Search for Course Codes
#     codes = extract_asu_course_numbers(query)
#     for code in codes:
#         add_docs(retriever.invoke(f"{code} prerequisites and description"))
    
#     return all_docs

# # ─── Execution Logic ─────────────────────────────────────────────────────────
# def ask_advisor(query):
#     docs = get_relevant_docs(query)
#     context_text = format_docs(docs)
    
#     # Debug info to see if retrieval is working
#     # print(f"DEBUG: Found {len(docs)} relevant chunks for {query}")
    
#     response = (prompt | llm | StrOutputParser()).invoke({
#         "context": context_text,
#         "question": query
#     })
#     return response

# # ─── Test Run ────────────────────────────────────────────────────────────────
# if __name__ == "__main__":
#     print("\n" + "="*50)
#     print("ASU CS ACADEMIC ADVISOR - LIVE")
#     print("Type 'exit' to quit")
#     print("="*50 + "\n")

#     while True:
#         q = input("Student: ").strip()
#         if q.lower() in ["exit", "quit"]:
#             break
#         if not q:
#             continue
        
#         print("\nAdvisor: ")
#         print(ask_advisor(q))
#         print("-" * 30)





import os
import re
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_pinecone import PineconeVectorStore
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from pinecone import Pinecone

load_dotenv()

# --- 1. Tools & Setup (Foundation) ---
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-mpnet-base-v2")
pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index = pc.Index("asu-catalog") 
vectorstore = PineconeVectorStore(index=index, embedding=embeddings)
retriever = vectorstore.as_retriever(search_kwargs={"k": 8})

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.1)

# --- 2. Agentic Prompt (Mandatory Format) ---
# Yahan humne PDF ke according headings change ki hain [cite: 106, 108, 109, 110, 111]
AGENT_PROMPT_TEMPLATE = """You are an Agentic ASU Academic Advisor. 
Strictly use the retrieved context to answer. If not in context, say you don't know.

REQUIRED OUTPUT FORMAT:
Answer/Plan: [Direct answer or course plan]
Why: [Reasoning based on prerequisites/rules in context]
Citations: [Source URL + Chunk ID]
Clarifying Questions: [Ask 1-5 questions if student major/grades/history is missing]
Assumptions / Not in catalog: [List what info was missing from documents]

CONTEXT:
{context}

STUDENT QUERY:
{question}
"""

prompt = PromptTemplate(input_variables=["context", "question"], template=AGENT_PROMPT_TEMPLATE)

# --- 3. Agent Functions (The "Agentic" Part) ---

def intake_agent(query):
    """Stage 1: Analyzes if query needs course planning or simple info [cite: 100]"""
    # Simply passes query to the next stage for now
    return query

def catalog_retriever_agent(query):
    """Stage 2: Semantic + Keyword Retrieval [cite: 101]"""
    # Tera purana logic yahan use ho raha hai
    docs = retriever.invoke(query)
    # Keyword search for course codes
    codes = re.findall(r'\b[A-Z]{2,4}\s?\d{3}\b', query.upper())
    for code in codes:
        docs.extend(retriever.invoke(f"{code} prerequisites"))
    
    formatted_docs = []
    for i, doc in enumerate(docs):
        url = doc.metadata.get("url", "N/A")
        formatted_docs.append(f"[Chunk {i}] Source: {url}\n{doc.page_content}")
    return "\n\n---\n\n".join(formatted_docs)

def planner_auditor_agent(query, context):
    """Stage 3: Generates grounded response in mandatory format [cite: 102, 103]"""
    chain = prompt | llm | StrOutputParser()
    return chain.invoke({"context": context, "question": query})

# --- 4. Execution Flow ---
def ask_advisor(user_query):
    query = intake_agent(user_query)
    context = catalog_retriever_agent(query)
    response = planner_auditor_agent(query, context)
    return response

if __name__ == "__main__":
    print("ASU AGENTIC ADVISOR ACTIVE...")
    while True:
        q = input("\nStudent: ")
        if q.lower() in ['exit', 'quit']: break
        print(f"\nAdvisor:\n{ask_advisor(q)}")