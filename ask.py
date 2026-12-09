"""Ask a question: retrieve chunks from Chroma, then let a local LLM answer from them only."""
import sys

from langchain_chroma import Chroma
from langchain_ollama import ChatOllama, OllamaEmbeddings

from ingest import DB_DIR, EMBED_MODEL

LLM_MODEL = "qwen3.5:4b"
TOP_K = 4

PROMPT = """You are a study assistant. Answer the question using ONLY the context below.
If the context does not contain the answer, reply exactly: "I don't know based on my notes."
Be concise.

Context:
{context}

Question: {question}
Answer:"""


def ask(question: str) -> None:
    store = Chroma(
        collection_name="notes",
        embedding_function=OllamaEmbeddings(model=EMBED_MODEL),
        persist_directory=DB_DIR,
    )
    docs = store.similarity_search(question, k=TOP_K)
    context = "\n\n".join(
        f"[{d.metadata['source']}] {d.page_content}" for d in docs
    )
    llm = ChatOllama(model=LLM_MODEL, temperature=0, reasoning=False)
    answer = llm.invoke(PROMPT.format(context=context, question=question))
    print(answer.content.strip())
    print("\nSources:")
    for src in dict.fromkeys(d.metadata["source"] for d in docs):
        print(f" - {src}")


if __name__ == "__main__":
    ask(" ".join(sys.argv[1:]) or "What is RAG?")
