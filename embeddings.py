from pathlib import Path

from sentence_transformers import SentenceTransformer


MODEL_ID = "intfloat/multilingual-e5-small"
MODEL_CACHE_DIR = Path(__file__).resolve().parent / ".cache" / "huggingface" / "hub"


def load_embedding_model(*, local_files_only: bool = False) -> SentenceTransformer:
    """Load the E5 model on CPU, downloading missing files when allowed."""
    return SentenceTransformer(
        MODEL_ID,
        cache_folder=str(MODEL_CACHE_DIR),
        device="cpu",
        local_files_only=local_files_only,
    )
