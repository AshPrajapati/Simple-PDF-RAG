import ollama

from app.core.config import settings


class EmbeddingService:
    def embed(self, text):
        embeddings_response = ollama.embeddings(model=settings.EMBEDDING_MODEL_NAME, prompt=text)
        return embeddings_response["embedding"]
