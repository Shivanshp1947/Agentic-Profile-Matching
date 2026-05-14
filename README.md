# 🤖 Agentic Profile Matching System

An AI-powered Agentic Resume Screening and Profile Matching System built using **LangGraph**, **RAG (Retrieval-Augmented Generation)**, **ChromaDB**, and **Streamlit**.

This project intelligently matches candidate resumes with job descriptions using:
- Semantic Search
- Embedding-based Retrieval
- Multi-step Agent Workflow
- Candidate Ranking
- Explainable AI Reasoning
- Conversational Hiring Assistant

---

# 🚀 Features

## ✅ LangGraph-based Agent Workflow

The system follows a complete multi-node agent pipeline:

START → Parse JD → Extract Requirements → Search Resumes → Rank Candidates → Generate Report → END

Implemented using:
- LangGraph
- Stateful Agent Architecture
- Multi-step reasoning

---

## ✅ RAG-based Resume Retrieval

Uses:
- HuggingFace Embeddings
- ChromaDB Vector Store
- Semantic Similarity Search

Supports:
- PDF resumes
- TXT resumes
- DOCX resumes

---

## ✅ Conversational Hiring Assistant

Supports natural language queries like:

```text
Find React developers with 3+ years experience
```

```text
prioritize Node.js and AI
```

```text
Compare the top 3 matches side by side
```

```text
Why did candidate 1 rank higher?
```

```text
deep analysis of top 10
```

```text
generate hire/no-hire recommendation
```

---

# 🧠 Advanced Capabilities

## ✅ Multi-Round Screening

### Round 1
Initial semantic screening of resumes.

### Round 2
Deep analysis of shortlisted candidates.

### Round 3
Final hiring recommendations.

---

## ✅ Explainable AI

The system explains:
- Why candidates ranked higher
- Skill match reasoning
- Semantic similarity scores
- Missing skills
- Improvement suggestions

---

## ✅ Candidate Comparison

Side-by-side comparison of shortlisted candidates.

Example:
- Skills
- Scores
- Recommendations
- Ranking reasons

---

## ✅ Iterative Refinement

Users can refine requirements dynamically during conversation.

Example:
```text
Find React developers
```

then:

```text
prioritize Node.js and AI
```

The agent:
- re-ranks candidates
- updates reasoning
- explains ranking changes

---

# 🏗️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend |
| LangGraph | Agent Workflow |
| LangChain | LLM/RAG Framework |
| ChromaDB | Vector Database |
| HuggingFace | Embeddings |
| Streamlit | UI |
| PyPDFLoader | PDF Parsing |
| Docx2txt | DOCX Parsing |

---

# 📂 Project Structure

```text
3 Agentic Profile Matching/
│
├── agents/
│   ├── graph_builder.py
│   ├── matching_agent.py
│   └── state.py
│
├── tools/
│   ├── fs_tools.py
│   ├── matching_tools.py
│   └── rag_tools.py
│
├── ui/
│   └── streamlit_app.py
│
├── data/
│   └── resumes/
│
├── outputs/
│
├── vector_db/
│
├── notebook/
│   └── experimentation.ipynb
│
├── resume_rag.py
├── requirements.txt
├── .env
└── README.md
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone <your-github-repo-link>
cd "3 Agentic Profile Matching"
```

---

## 2️⃣ Create Virtual Environment

```bash
python -m venv rag_env
```

Activate:

### Windows
```bash
rag_env\Scripts\activate
```

### Linux/Mac
```bash
source rag_env/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file:

```env
OPENAI_API_KEY=your_openai_api_key
HF_HUB_DISABLE_TELEMETRY=1
TOKENIZERS_PARALLELISM=false
```

---

# 📚 Create Vector Database

Run:

```bash
python resume_rag.py
```

Expected Output:

```text
Loading resumes...

Chunking resumes...

Creating Vector DB...

✅ Vector DB created successfully!
```

---

# ▶️ Run Streamlit App

```bash
streamlit run ui/streamlit_app.py
```

Then open:

```text
http://localhost:8501
```

---

# 💬 Example Queries

## 🔍 Candidate Search

```text
Find React developers with 3+ years experience
```

---

## 🔄 Iterative Refinement

```text
prioritize Node.js and AI
```

---

## 📊 Candidate Comparison

```text
Compare the top 3 matches side by side
```

---

## ❓ Ranking Explanation

```text
Why did candidate 1 rank higher?
```

---

## 🧠 Deep Analysis

```text
deep analysis of top 10
```

---

## ✅ Final Hiring Recommendation

```text
generate hire/no-hire recommendation
```

---

# 🧩 LangGraph Workflow

The system workflow:

```text
START
   ↓
Parse JD
   ↓
Extract Requirements
   ↓
Search Resumes
   ↓
Rank Candidates
   ↓
Generate Report
   ↓
END
```

---

# 📈 Scoring Logic

Final candidate score is calculated using:

- Semantic Similarity Score
- Skill Match Ratio
- Experience Match
- Missing Skills Penalty

---

# 📌 Supported Resume Formats

| Format | Supported |
|---|---|
| PDF | ✅ |
| TXT | ✅ |
| DOCX | ✅ |

---

# 📷 Streamlit UI Features

- Interactive conversational interface
- Dynamic candidate ranking
- Deep analysis reports
- Hiring recommendations
- Ranking explanations

---

# 📊 Sample Output

```text
TOP MATCHES

1. Aman Bansal
Score: 91.63
Skills: node, ai
Recommendation: STRONG HIRE
```

---

# 🎥 Demo Features

The demo showcases:
- LangGraph workflow
- Resume ingestion
- ChromaDB vector search
- Conversational hiring assistant
- Multi-round screening
- Explainable ranking
- Iterative refinement

---

# 📦 Deliverables

✅ LangGraph-based implementation  
✅ RAG-based retrieval system  
✅ Streamlit UI  
✅ ChromaDB vector database  
✅ Multi-round candidate screening  
✅ Explainable AI reports  
✅ GitHub repository  
✅ Demo video  

---

# 👨‍💻 Author

**Shivansh Pandey**

B.Tech CSE | M.Tech CSE  
AI/ML & Full Stack Development Enthusiast

---

# 📄 License

This project is developed for educational and learning purposes.