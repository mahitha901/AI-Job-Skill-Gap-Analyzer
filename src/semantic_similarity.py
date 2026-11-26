
from functools import lru_cache
from sentence_transformers import SentenceTransformer


@lru_cache(maxsize=1)
def load_model():
    model = SentenceTransformer("all-MiniLM-L6-v2")
    return model


def calculate_semantic_similarity(resume_text, job_description):

    model = load_model()

    embeddings = model.encode(
        [resume_text, job_description],
        normalize_embeddings=True
    )

    similarity = float(embeddings[0] @ embeddings[1])

    return round(similarity, 4)
