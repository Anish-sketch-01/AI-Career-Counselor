# AI Career Counselor for Rural Youth


## Problem Statement

Rural youth often lack access to career counseling and information about jobs, scholarships, and government schemes.


## Solution

This project uses:

- IBM Docling
- FAISS
- Sentence Transformers
- Streamlit

to provide AI-powered career guidance.


## Features

- Career Recommendations
- Scholarship Information
- Government Scheme Guidance
- Skill Development Suggestions


## Tech Stack

- Python
- IBM Docling
- Streamlit
- FAISS
- Sentence Transformers


## Run

```bash
pip install -r requirements.txt
python ingest.py
python vector_store.py
streamlit run app.py


## Architecture

CAREER COUNCILING RURAL YOUTH
│
├── data
│   ├── pmkvy.pdf
│   ├── skill_india.pdf
│   └── scholarships.pdf
│
├── app.py
├── career_bot.py
├── ingest.py
├── vector_store.py
├── requirements.txt
│
├── career_data.txt
├── career_index.faiss
└── chunks.pkl


## Project Architecture

Government PDFs
Skill Development PDFs
Career Guidance PDFs
Scholarship PDFs
        |
        v
   IBM Docling
(Document Extraction)
        |
        v
 Structured Text
        |
        v
 Vector Database
    (FAISS)
        |
        v
    AI Chatbot
 (LangChain + LLM)
        |
        v
  Student asks:
 "I like farming and technology.
  Which career should I choose?"

        |
        v

 Personalized Career Advice


## Technology Stack

| Component           | Technology            |
| ------------------- | --------------------- |
| Frontend            | Streamlit             |
| Backend             | Python                |
| Document Processing | IBM Docling           |
| Embeddings          | Sentence Transformers |
| Vector DB           | FAISS                 |
| AI Model            | Gemini/OpenAI         |
| Deployment          | GitHub                |
