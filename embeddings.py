from pathlib import Path

from sentence_transformers import SentenceTransformer
import numpy as np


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
    model = load_embedding_model()

    query = "query: Мне привезли испорченное молоко"
    passages = [
        "passage: Возврат товаров ненадлежащего качества",
        "passage: Способы оплаты заказа",
        "passage: Правила применения промокодов",
        "passage: Отмена заказа покупателем",
    ]

    query_embedding = model.encode(query, normalize_embeddings=True)
    passages_embeddings = model.encode(passages, normalize_embeddings=True)

    similarity_scores = np.dot(passages_embeddings, query_embedding)


    print("Embedding:", query_embedding)
    print("Type:", type(query_embedding))
    print("Shape:", query_embedding.shape)
    print("Dimensions:", len(query_embedding))

    print("Embedding:", passages_embeddings)
    print("Type:", type(passages_embeddings))
    print("Shape:", passages_embeddings.shape)
    print("Dimensions:", passages_embeddings.shape[1])
    print(similarity_scores)

    result = list(zip(passages, similarity_scores))
    print(result)
    result = [('passage: Возврат товаров ненадлежащего качества', np.float32(0.8526459)), ('passage: Способы оплаты заказа', np.float32(0.83775675)), ('passage: Правила применения промокодов', np.float32(0.838019)), ('passage: Отмена заказа покупателем', np.float32(0.8466016))]
    sorted_results = sorted(
        result,
        key=lambda item: item[1],
        reverse=True
    )
    print(sorted_results)

# NEW: Точка входа
if __name__ == "__main__":
    main()