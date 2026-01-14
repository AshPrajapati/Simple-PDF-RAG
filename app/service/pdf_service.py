import pypdf


class PdfService:
    def extract_text(self, pdf_path):
        reader = pypdf.PdfReader(pdf_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return text
