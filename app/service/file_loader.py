import os.path

from app.service.pdf_service import PdfService


class FileLoader:
    def __init__(self, pdf_service: PdfService):
        self.pdf_service = pdf_service

    def load(self, file_path: str) -> str | None:
        extension = os.path.splitext(file_path)[1].lower()
        if extension == ".pdf":
            return self.pdf_service.extract_text(file_path)
        return None
