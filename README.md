# ASU Academic RAG - Computer Science Advisor

### 📊 Project Overview
Developed a specialized RAG (Retrieval-Augmented Generation) system to act as an Academic Advisor for Arizona State University's CS Department. 

**Key Achievements:**
- **Massive Context:** Indexed **27,848 words** of official ASU policies, course catalogs, and FAQs.
- **Precision Retrieval:** Used `all-mpnet-base-v2` embeddings for high-dimensional semantic search.
- **Zero Hallucination:** Strict system prompting ensures the model only answers from provided academic context.

### 🛠️ Tech Stack
- **LLM:** Google Gemini 1.5 Flash
- **Vector DB:** Pinecone (Serverless)
- **Framework:** LangChain
- **Embeddings:** HuggingFace `all-mpnet-base-v2` (768 Dimensions)

### 📈 Dataset Statistics
- **Total Items:** 35 (15 Courses, 10 Policies, 10 Deep-dive FAQs)
- **Total Word Count:** 27,848 words
- **Avg. Item Length:** 800-1000 words (Ensuring deep context for complex queries)

### 🧪 Evaluation Highlights
The system was tested across 15+ complex scenarios including:
- **Academic Integrity:** Detailed breakdown of Level 1 & Level 2 consequences.
- **Major Changes:** Step-by-step process for non-CS majors to transition.
- **Medical Withdrawals:** Handling of policy exceptions and deadlines.

### 🚀 How to Run
1. **Setup Environment:** Create a `.env` file with `PINECONE_API_KEY` and `GEMINI_API_KEY`.
2. **Install Dependencies:** `pip install -r requirements.txt`
3. **Data Ingestion:** Run `python ingest.py` to index the ASU catalog into Pinecone.
4. **Start Advisor:** Run `python main.py` for the interactive CLI session.