from functools import lru_cache

import numpy as np
from sentence_transformers import SentenceTransformer
from rapidfuzz import fuzz


MODEL_NAME = "all-MiniLM-L6-v2"


@lru_cache(maxsize=1)
def get_embedding_model():
    return SentenceTransformer(
        MODEL_NAME,
        device="cpu"
    )


def normalize_text(text: str) -> str:
    return " ".join(text.lower().strip().split())


def generate_embeddings(texts: list[str]) -> np.ndarray:

    model = get_embedding_model()

    normalized_texts = [
        normalize_text(text)
        for text in texts
    ]

    embeddings = model.encode(
        normalized_texts,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embeddings


def calculate_semantic_similarity(
    title1: str,
    title2: str
) -> float:

    embeddings = generate_embeddings(
        [title1, title2]
    )

    similarity = np.dot(
        embeddings[0],
        embeddings[1]
    )

    return round(float(similarity), 4)


def calculate_fuzzy_similarity(
    title1: str,
    title2: str
) -> float:

    score = fuzz.token_sort_ratio(
        normalize_text(title1),
        normalize_text(title2)
    )

    return round(score / 100, 4)


def calculate_product_similarity(
    title1: str,
    title2: str
) -> dict:

    semantic_score = calculate_semantic_similarity(
        title1,
        title2
    )

    fuzzy_score = calculate_fuzzy_similarity(
        title1,
        title2
    )

    final_score = (
        0.7 * max(0.0, semantic_score) +
        0.3 * fuzzy_score
    )

    return {
        "semantic_similarity": semantic_score,
        "fuzzy_similarity": fuzzy_score,
        "final_similarity": round(final_score, 4)
    }