import streamlit as st
from rag_pipeline import build_index, search_index

st.set_page_config(page_title="RAG PDF Query System")
st.title("RAG-PDF: AI-Powered Document Query System")

uploaded_file = st.file_uploader("Upload a PDF", type=["pdf"])

if uploaded_file:
    with st.spinner("Processing PDF and building vector index..."):
        index, chunks, model = build_index(uploaded_file)

    st.success(f"PDF processed successfully. {len(chunks)} text chunks indexed.")

    question = st.text_input("Ask a question about the PDF")

    if question:
        results = search_index(question, index, chunks, model, k=3)

        st.subheader("Answer")
        st.write("The most relevant information from the document is:")

        for i, (chunk, score) in enumerate(results, 1):
            st.markdown(f"**Relevant Context {i} (similarity: {score:.2f})**")
            st.write(chunk)
