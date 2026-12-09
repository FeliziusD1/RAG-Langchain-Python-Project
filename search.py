"""Retrieval-only test: show which chunks come back for a question."""
import sys

from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

from ingest import DB_DIR, EMBED_MODEL

query = " ".join(sys.argv[1:]) or "What is a vector database?"
store = Chroma(
    collection_name="notes",
    embedding_function=OllamaEmbeddings(model=EMBED_MODEL),
    persist_directory=DB_DIR,
)
for doc in store.similarity_search(query, k=4):
    print(f"--- {doc.metadata['source']}  {doc.metadata}")
    print(doc.page_content[:300], "\n")
