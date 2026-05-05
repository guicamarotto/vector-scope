import hashlib
import logging
import time

from django.conf import settings
from django.core.cache import cache
from rest_framework.decorators import api_view
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework import status

from apps.ml.embedding_service import EmbeddingService
from apps.documents.models import Document, DocumentEmbedding

logger = logging.getLogger(__name__)

MAX_RESULTS = 10

from pgvector.django import CosineDistance

def _cache_key(query: str) -> str:
    return "search:" + hashlib.sha256(query.encode()).hexdigest()


def _excerpt(content: str, max_len: int = 200) -> str:
    return content[:max_len].rstrip() + ("…" if len(content) > max_len else "")


@api_view(["GET"])
def search(request: Request) -> Response:
    query = request.query_params.get("q", "").strip()
    if not query:
        return Response(
            {"error": "Query parameter 'q' is required."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    start = time.monotonic()
    cache_key = _cache_key(query)
    cached = cache.get(cache_key)

    if cached is not None:
        duration_ms = round((time.monotonic() - start) * 1000, 2)
        logger.info(
            "search_cache_hit",
            extra={"query": query, "duration_ms": duration_ms, "cache_hit": True},
        )
        return Response({"query": query, "cached": True, "results": cached})

    # Generate query embedding
    vector = EmbeddingService.get_instance().encode(query)

    # pgvector cosine distance (<=> operator), ascending = most similar first
    results_qs = (
        DocumentEmbedding.objects.select_related("document")
        .annotate(distance=CosineDistance("vector", vector))
        .order_by("distance")
        [:MAX_RESULTS]
    )

    results = [
        {
            "id": emb.document.id,
            "title": emb.document.title,
            "excerpt": _excerpt(emb.document.content),
            "score": round(1 - float(emb.distance), 4),
        }
        for emb in results_qs
    ]

    ttl = getattr(settings, "SEARCH_CACHE_TTL", 60)
    cache.set(cache_key, results, timeout=ttl)

    duration_ms = round((time.monotonic() - start) * 1000, 2)
    logger.info(
        "search_executed",
        extra={
            "query": query,
            "duration_ms": duration_ms,
            "cache_hit": False,
            "result_count": len(results),
        },
    )

    return Response({"query": query, "cached": False, "results": results})
