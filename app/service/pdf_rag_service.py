import os.path

import ollama

from app.core.config import settings
from app.repository.pdf_rag_repository import PdfRagRepository
from app.service.embedding_service import EmbeddingService
from app.service.file_loader import FileLoader
from app.utils.text_splitter import chunk_text


class PdfRagService:
    def __init__(self, file_loader: FileLoader,
                 embedding_service: EmbeddingService,
                 pdf_rag_repository: PdfRagRepository):
        self.file_loader = file_loader
        self.embedding_service = embedding_service
        self.pdf_rag_repository = pdf_rag_repository

    def ingest(self, file_path):
        text = self.file_loader.load(file_path)
        chunks = chunk_text(text=text)
        ids = []
        embeddings = []

        for index, chunk in enumerate(chunks):
            ids.append(f"{os.path.basename(file_path)}-{index}")
            embeddings.append(self.embedding_service.embed(chunk))

        self.pdf_rag_repository.add_pdf(ids=ids, embeddings=embeddings, documents=chunks)
        return {"message": "PDF ingested successfully", "chunks_length": len(chunks)}

    def query(self, query):
        embedded_query = self.embedding_service.embed(query)
        result = self.pdf_rag_repository.query(embedded_query)
        retrieved_chunks = result["documents"][0]
        context = "\n\n".join(retrieved_chunks)

        prompt = self.get_prompt_text(context, query)
        result = ollama.generate(
            model=settings.MODEL_NAME,
            prompt=prompt
        )

        final_answer = result["response"]

        return {
            "query": query,
            "answer": final_answer,
            "context_used": retrieved_chunks
        }

    def get_prompt_text(self, context: str, query) -> str:
        prompt = f"""
        You are a helpful AI assistant. 
        Use context below to answer the question.

        CONTEXT:
        {context}

        QUESTION:
        {query}

        ANSWER:
        """
        return prompt
