# RAG-PDF: AI-Powered Document Query System

A simple Retrieval-Augmented Generation (RAG) project that allows users to upload a PDF and ask questions about its content.

## Features
- Upload a PDF document
- Extract text from the PDF
- Split text into smaller chunks
- Convert chunks into embeddings using Sentence Transformers
- Store and search embeddings using FAISS
- Retrieve the most relevant content for a user question
- Generate a context-grounded answer

## Technologies
- Python
- Streamlit
- FAISS
- Sentence Transformers
- PyPDF2
- Generative AI (optional provider integration)

## How the RAG pipeline works
1. User uploads a PDF
2. Text is extracted from the PDF
3. Text is split into chunks
4. Each chunk is converted into an embedding
5. Embeddings are stored in a FAISS index
6. User enters a question
7. The most relevant chunks are retrieved
8. The retrieved context is used to produce an answer

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

Open the local Streamlit URL shown in the terminal.

## Note
The project works without an external generative AI API by returning the most relevant retrieved context. You can later connect an LLM provider to generate more natural answers.
