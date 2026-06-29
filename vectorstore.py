import fitz
import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
import streamlit as st


class VectorStore:
    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path
        self.retrieve_top_k = 4
        self.persist_dir = "./chroma_db"
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        self.vectorstore = None
        self.load_and_index()

    def load_and_index(self):
        if os.path.exists(self.persist_dir) and os.listdir(self.persist_dir):
            self.vectorstore = Chroma(
                persist_directory=self.persist_dir,
                embedding_function=self.embeddings
            )
            return

        text = self.extract_text()

        if not text.strip():
            st.error("❌ Could not extract text from this PDF. It may be a scanned or image-based PDF. Please upload a text-based PDF.")
            st.stop()

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            separators=["\n\n", "\n", ". ", " ", ""]
        )
        chunks = splitter.create_documents([text])

        if not chunks:
            st.error("❌ PDF was too short or empty after processing. Please try a different PDF.")
            st.stop()

        self.vectorstore = Chroma.from_documents(
            documents=chunks,
            embedding=self.embeddings,
            persist_directory=self.persist_dir
        )

    def extract_text(self) -> str:
        text = ""
        try:
            with fitz.open(self.pdf_path) as pdf:
                for page in pdf:
                    text += page.get_text("text")
        except Exception as e:
            st.error(f"❌ Failed to read PDF: {e}")
            st.stop()
        return text

    def retrieve(self, query: str) -> list:
        if self.vectorstore is None:
            return []
        results = self.vectorstore.similarity_search(query, k=self.retrieve_top_k)
        return [{"text": doc.page_content} for doc in results]
