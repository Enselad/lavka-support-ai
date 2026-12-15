import re

import numpy as np
from numpy.typing import NDArray

from app.db.connection import get_connection
from documents import chunk_documents, load_documents
from embeddings import load_embedding_model


EMBEDDING_DIMENSION = 384
ChunkRow = tuple[str, int, str, list[str], NDArray[np.float32]]

INSERT_CHUNK = """
    INSERT INTO chunks (source, chunk_id, text, source_urls, embedding)
    VALUES (%s, %s, %s, %s, %s)
    ON CONFLICT (source, chunk_id) DO NOTHING
"""


def _source_urls(markdown: str) -> list[str]:
    _, _, sources = markdown.partition("\n## Источники\n")
    sources = sources.split("\n## ", maxsplit=1)[0]
    return list(dict.fromkeys(re.findall(r"\]\((https?://[^\s)]+)\)", sources)))


def insert_chunks(rows: list[ChunkRow]) -> int:
    """Insert a batch in one transaction and return the number of new rows."""
    with get_connection() as connection, connection.cursor() as cursor:
        cursor.executemany(INSERT_CHUNK, rows)
        return cursor.rowcount


def load_chunks() -> int:
    """Read the knowledge base, encode its chunks and insert new rows."""
    documents = load_documents()
    chunks = chunk_documents(documents)
    if not chunks:
        return 0

    urls_by_source = {
        source: _source_urls(markdown) for source, markdown in documents.items()
    }
    passages = [f"passage: {chunk['text']}" for chunk in chunks]
    model = load_embedding_model()
    vectors = model.encode(passages, normalize_embeddings=True)
    if vectors.shape != (len(chunks), EMBEDDING_DIMENSION):
        raise ValueError(f"Unexpected embedding batch shape: {vectors.shape}")

    rows = [
        (
            chunk["source"],
            chunk["chunk_id"],
            chunk["text"],
            urls_by_source[chunk["source"]],
            vector,
        )
        for chunk, vector in zip(chunks, vectors)
    ]
    return insert_chunks(rows)


if __name__ == "__main__":
    print(f"Добавлено чанков: {load_chunks()}")
