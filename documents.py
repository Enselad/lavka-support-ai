from pathlib import Path


DOCS_DIR = Path(__file__).resolve().parent / "data" / "docs"


def load_documents() -> dict[str, str]:
    """Return Markdown document contents keyed by filename."""
    documents: dict[str, str] = {}
    for path in sorted(DOCS_DIR.glob("*.md")):
        if path.is_file() and not path.is_symlink():
            documents[path.name] = path.read_text(encoding="utf-8")
    return documents

load_documents()