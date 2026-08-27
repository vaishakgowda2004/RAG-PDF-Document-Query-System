# Project Explanation

## What is this project?
This project is a simple RAG-based system for asking questions about PDF documents.

## My contribution / workflow
- Upload a PDF document
- Extract text using PyPDF2
- Split the text into smaller chunks
- Generate embeddings using Sentence Transformers
- Store embeddings in FAISS for semantic search
- Convert the user's question into an embedding
- Retrieve the most relevant PDF content

## Interview explanation
“I built a simple RAG-based PDF document query system using Python. When a user uploads a PDF, the application extracts the text and splits it into smaller chunks. I used Sentence Transformers to convert the chunks into embeddings and stored them in FAISS for semantic search. When a user asks a question, the system retrieves the most relevant chunks and displays context-based information.”

## RAG
RAG stands for Retrieval-Augmented Generation. It combines information retrieval with a generative model to provide answers based on relevant document context.
