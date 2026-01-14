import chromadb


def get_chroma_client():
    persistent_client = chromadb.PersistentClient(path="db/")
    return persistent_client


chroma_client = get_chroma_client()

pdf_rag_collection = chroma_client.get_or_create_collection(
    name="pdf_rag_collection",
)
