"""Load Markdown notes, split them by heading, embed them locally and store them in Chroma."""
from pathlib import Path

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings
from langchain_text_splitters import MarkdownHeaderTextSplitter, RecursiveCharacterTextSplitter

KB_DIR = Path("AI_Knowledge_Base")
DB_DIR = "chroma_db"
EMBED_MODEL = "nomic-embed-text"

HEADERS = [("#", "h1"), ("##", "h2"), ("###", "h3")]


def load_chunks() -> list[Document]:
    by_heading = MarkdownHeaderTextSplitter(HEADERS)
    by_size = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
    chunks = []
    for path in sorted(KB_DIR.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        for section in by_heading.split_text(text):
            section.metadata["source"] = path.as_posix()
            section.metadata["category"] = path.parent.name
            chunks.extend(by_size.split_documents([section]))
    return chunks


def main() -> None:
    chunks = load_chunks()
    print(f"Created {len(chunks)} chunks from {KB_DIR}")
    store = Chroma(
        collection_name="notes",
        embedding_function=OllamaEmbeddings(model=EMBED_MODEL),
        persist_directory=DB_DIR,
    )
    store.reset_collection()
    store.add_documents(chunks)
    print(f"Stored in {DB_DIR}")


if __name__ == "__main__":
    main()
