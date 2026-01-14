from fastapi import FastAPI

from app.controller.pdf_rag_controller import router

app = FastAPI(title="Simple PDF RAG")
app.include_router(router)


@app.get("/")
async def root():
    return {"status": "ok"}
