**PDF RAG FastAPI Application**

A lightweight Retrieval-Augmented Generation (RAG) application built using:
- FastAPI
- ChromaDB (local, in-memory)
- Ollama
- Llama 3.1 8B (for generation)
- Nomic-Embed-Text (for embeddings)

This project allows you to ingest PDFs → store embeddings in ChromaDB → ask semantic questions using a local LLM via Ollama.

<hr>

**Setup:**

- Setup (Python 3.11) venv in pycharm or any other ide
- Install dependencies
  
  `pip install -r requirements.txt`
  
- create .env

  example:
  
  ```
    MODEL_NAME=llama3.1:8b
    EMBEDDING_MODEL_NAME=nomic-embed-text
  ```
  These values are used by:
  
    - MODEL_NAME: The local Ollama model used for generation
    - EMBEDDING_MODEL_NAME: The embedding model used for semantic search
<hr>

▶️ **Running the Application**

**_NOTE:_**
Make sure Ollama is installed and running

Run the following command to start the fastapi application:

`
uvicorn app.main:app --reload
`

Server runs on:

- http://127.0.0.1:8000
- Swagger Docs: http://127.0.0.1:8000/docs
<hr>

**API Endpoints**

1️⃣ _/ingest — Ingest a PDF_

Method: GET

`
GET /ingest?file_path=/absolute/path/to/file.pdf
`

_**NOTE:**_
You must manually place your PDF inside the /data folder before calling this endpoint.

Example:

`/data/my_pdf.pdf   ← User must put this file manually`


Then call:

`GET /ingest?file_path=my_pdf.pdf`

What happens:
- Reads /data/my_pdf.pdf
- Extracts text and chunks
- Generates embeddings via nomic-embed-text
- Stores them in ChromaDB

2️⃣ _/query — Query the RAG system_

Method: GET

`GET /query?q=your question`

Steps performed:
- Converts your question into embedding
- Runs search in ChromaDB
- Sends retrieved context to Llama 3.1
- Returns answer to the query

