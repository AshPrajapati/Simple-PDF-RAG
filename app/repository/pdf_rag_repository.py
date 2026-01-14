from chromadb.api.models.Collection import Collection


class PdfRagRepository:
    def __init__(self, pdf_rag_collection: Collection):
        self.pdf_rag_collection = pdf_rag_collection

    def add_pdf(self, ids, documents, embeddings):
        self.pdf_rag_collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=documents
        )

    def query(self, embedded_query, n_results=5):
        return self.pdf_rag_collection.query(
            query_embeddings=[embedded_query],
            n_results=n_results
        )
