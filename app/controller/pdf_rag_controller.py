from fastapi import APIRouter

from app.core.chroma_db import pdf_rag_collection
from app.repository.pdf_rag_repository import PdfRagRepository
from app.service.embedding_service import EmbeddingService
from app.service.file_loader import FileLoader
from app.service.pdf_rag_service import PdfRagService
from app.service.pdf_service import PdfService

router = APIRouter(
    tags=["PDF-RAG"],
    prefix="/pdf-rag"
)

pdf_service = PdfService()
file_loader = FileLoader(pdf_service)
embedding_service = EmbeddingService()
pdf_rag_repository = PdfRagRepository(pdf_rag_collection)
service = PdfRagService(file_loader, embedding_service, pdf_rag_repository)


@router.post("/ingest")
def ingest(file_path: str):
    return service.ingest(file_path)


@router.get("/query")
async def query(q: str):
    return service.query(query=q)
