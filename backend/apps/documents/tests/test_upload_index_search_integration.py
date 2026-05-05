from unittest.mock import MagicMock, patch

import pytest
from rest_framework.test import APIClient

from apps.documents.models import Document, DocumentEmbedding


@pytest.mark.django_db
def test_upload_index_and_search_pipeline(settings):
    settings.CELERY_TASK_ALWAYS_EAGER = True
    settings.CELERY_TASK_EAGER_PROPAGATES = True

    fake_service = MagicMock()
    fake_service.encode.return_value = [0.01] * 384

    client = APIClient()

    with patch("apps.ml.embedding_service.EmbeddingService.get_instance", return_value=fake_service):
        create_response = client.post(
            "/api/documents/",
            {
                "title": "Integration Doc",
                "content": "Asynchronous indexing and semantic retrieval with pgvector.",
            },
            format="json",
        )

        assert create_response.status_code == 201
        doc_id = create_response.json()["id"]

        doc = Document.objects.get(id=doc_id)
        assert doc.status == Document.Status.INDEXED
        assert DocumentEmbedding.objects.filter(document_id=doc_id).exists()

        search_response = client.get("/api/search/", {"q": "semantic retrieval"})
        assert search_response.status_code == 200
        payload = search_response.json()
        assert payload["results"]
        assert payload["results"][0]["id"] == doc_id
