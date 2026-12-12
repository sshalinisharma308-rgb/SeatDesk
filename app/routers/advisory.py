from fastapi import APIRouter, Query
from advisories import ADVISORIES
from mock_llm import mock_embed

import math

router = APIRouter(prefix="/advisories", tags=["Advisories"])


def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))

    if norm_a == 0 or norm_b == 0:
        return 0.0

    return dot / (norm_a * norm_b)


@router.get("/search")
def search_advisories(
    q: str = Query(..., min_length=3),
    top_k: int = Query(3, ge=1, le=8)
):
    query_vector = mock_embed(q)
    results = []

    for item in ADVISORIES:
        text = item["title"] + " " + item["text"]
        vector = mock_embed(text)

        score = cosine_similarity(query_vector, vector)

        results.append({
            "id": item["id"],
            "title": item["title"],
            "score": round(score, 4)
        })

    results.sort(key=lambda item: (-item["score"], item["id"]))

    return results[:top_k]