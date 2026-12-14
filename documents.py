from pathlib import Path


DOCS_DIR = Path(__file__).resolve().parent / "data" / "docs"

def main():
    documents = load_documents()
    for source, text in documents.items():
        print(f"{source}: {len(text)} characters")

    print(f"Total documents: {len(documents)}")
    chunks = chunk_documents(documents)
    print(f"Total chunks: {len(chunks)}")
    print(chunks)


def load_documents() -> dict[str, str]:
    """Return Markdown document contents keyed by filename."""
    documents: dict[str, str] = {}
    for path in sorted(DOCS_DIR.glob("*.md")):
        if path.is_file() and not path.is_symlink():
            documents[path.name] = path.read_text(encoding="utf-8")
    return documents


def split_text(text:str, chunk_size: int = 500, overlap: int = 100) -> list[str]:
    chunks: list[str] = []

    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid chunk parameters")

    for i in  range (0, len(text), chunk_size - overlap):
        chunks.append(text[i:i + chunk_size])

        if i + chunk_size >= len(text):
            break
    return chunks

def chunk_documents(documents: dict[str, str]) -> list[dict]:
    document_chunks: list[dict] = []

    for source, text in documents.items():
        chunks = split_text(text)

        for index, chunk in enumerate(chunks):
            dictionary = {
                "source": source,
                "chunk_id": index,
                "text": chunk,
            }

            document_chunks.append(dictionary)

    return document_chunks

if __name__ == "__main__":
    main()

