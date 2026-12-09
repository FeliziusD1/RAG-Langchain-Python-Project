"""Settings shared by the whole project."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KB_DIR = ROOT / "AI_Knowledge_Base"
DB_DIR = ROOT / "chroma_db"

EMBED_MODEL = "nomic-embed-text"
LLM_MODEL = "qwen3.5:4b"

CHUNK_SIZE = 800
CHUNK_OVERLAP = 100
TOP_K = 4
