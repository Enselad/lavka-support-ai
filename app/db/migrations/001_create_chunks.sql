CREATE TABLE IF NOT EXISTS chunks (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    source TEXT NOT NULL,
    chunk_id INTEGER NOT NULL,
    text TEXT NOT NULL,
    source_urls TEXT[] NOT NULL,
    embedding VECTOR(384) NOT NULL,

    UNIQUE (source, chunk_id),
    CHECK (chunk_id >= 0)
);