from pathlib import Path
from time import perf_counter

import numpy as np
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


def main() -> None:
    start = perf_counter()
    model = load_embedding_model()
    model_loading_time = perf_counter() - start

    query = "query: Мне привезли испорченное молоко"

    passages = [
        "passage: Возврат товаров ненадлежащего качества",
        "passage: Способы оплаты заказа",
        "passage: Правила применения промокодов",
        "passage: Отмена заказа покупателем",
    ]

    # Векторизация вопроса
    start = perf_counter()
    query_embedding = model.encode(query, normalize_embeddings=True)
    query_encoding_time = perf_counter() - start

    # Пакетная векторизация документов
    start = perf_counter()
    passages_embeddings = model.encode(passages, normalize_embeddings=True)
    batch_encoding_time = perf_counter() - start

    # Поиск Top-K
    start = perf_counter()

    similarity_scores = np.dot(passages_embeddings, query_embedding)

    results = list(zip(passages, similarity_scores))

    sorted_results = sorted(
        results,
        key=lambda item: item[1],
        reverse=True,
    )

    top_k = 3
    best_results = sorted_results[:top_k]

    retrieval_time = perf_counter() - start

    # Информация об эмбеддингах
    print("\n--- Embedding information ---")
    print(f"Query shape: {query_embedding.shape}")
    print(f"Passages shape: {passages_embeddings.shape}")
    print(f"Embedding dimensions: {query_embedding.shape[0]}")

    # Результаты поиска
    print(f"\n--- Top-{top_k} relevant passages ---")
    print(f"Query: {query}\n")

    for index, (passage, score) in enumerate(best_results, start=1):
        print(f"{index}. {passage} — {score:.4f}")

    # Производительность
    print("\n--- Performance ---")
    print(f"Model loading: {model_loading_time:.3f} sec")
    print(f"Query encoding: {query_encoding_time:.3f} sec")
    print(f"Batch encoding: {batch_encoding_time:.3f} sec")
    print(f"Retrieval: {retrieval_time * 1000:.3f} ms")


if __name__ == "__main__":
    main()