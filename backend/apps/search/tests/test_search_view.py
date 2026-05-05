from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import pytest
from rest_framework.test import APIClient


@pytest.mark.django_db
def test_search_returns_ranked_results_with_mocked_pgvector():
    client = APIClient()

    fake_embedding = [0.1] * 384
    fake_service = MagicMock()
    fake_service.encode.return_value = fake_embedding

    fake_doc = SimpleNamespace(
        id=123,
        title="Test Document",
        content="This is a semantic search test document.",
    )
    fake_result = SimpleNamespace(document=fake_doc, distance=0.08)

    with patch("apps.search.views.EmbeddingService.get_instance", return_value=fake_service), patch(
        "apps.search.views.CosineDistance", return_value="distance_expr"
    ) as cosine_distance_mock, patch("apps.search.views.DocumentEmbedding.objects") as objects_mock:
        objects_mock.select_related.return_value.annotate.return_value.order_by.return_value.__getitem__.return_value = [
            fake_result
        ]

        response = client.get("/api/search/", {"q": "semantic test"})

    assert response.status_code == 200
    data = response.json()
    assert data["cached"] is False
    assert len(data["results"]) == 1
    assert data["results"][0]["id"] == 123
    assert data["results"][0]["title"] == "Test Document"
    cosine_distance_mock.assert_called_once_with("vector", fake_embedding)


@pytest.mark.django_db
def test_search_cache_hit_skips_embedding_and_db():
    client = APIClient()

    with patch("apps.search.views._cache_key", return_value="search:cached"), patch(
        "apps.search.views.cache.get", return_value=[{"id": 1, "title": "Cached", "excerpt": "x", "score": 1.0}]
    ), patch("apps.search.views.EmbeddingService.get_instance") as embed_mock, patch(
        "apps.search.views.DocumentEmbedding.objects"
    ) as objects_mock:
        response = client.get("/api/search/", {"q": "cached query"})

    assert response.status_code == 200
    data = response.json()
    assert data["cached"] is True
    assert len(data["results"]) == 1
    embed_mock.assert_not_called()
    objects_mock.select_related.assert_not_called()
