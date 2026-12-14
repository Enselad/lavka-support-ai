from pathlib import Path


DOCS_DIR = Path(__file__).resolve().parent / "data" / "docs"

def main():
    documents = load_documents()
    for source, text in documents.items():
        print(f"{source}: {len(text)} characters")

    print(f"Total documents: {len(documents)}")


def load_documents() -> dict[str, str]:
    """Return Markdown document contents keyed by filename."""
    documents: dict[str, str] = {}
    for path in sorted(DOCS_DIR.glob("*.md")):
        if path.is_file() and not path.is_symlink():
            documents[path.name] = path.read_text(encoding="utf-8")
    return documents


def split_text(text:str, chunk_size: int = 500, overlap: int = 100) -> list[str]:
    chunks:list[str] = []

    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError(f"Invalid chunk size: {chunk_size}")

    for i in  range (0, len(text), chunk_size - overlap):
        chunks.append(text[i:i + chunk_size])

        if i + chunk_size >= len(text):
            break
    return chunks

if __name__ == "__main__":
    main()

