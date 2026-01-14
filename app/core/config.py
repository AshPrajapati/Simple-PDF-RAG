import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    MODEL_NAME = os.getenv("MODEL_NAME", "llama3.1:8b")
    EMBEDDING_MODEL_NAME = os.getenv("EMBEDDING_MODEL_NAME", "nomic-embed-text")


settings = Settings()
