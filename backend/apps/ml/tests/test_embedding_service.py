import pytest
from unittest.mock import MagicMock, patch


def test_encode_returns_list_of_floats():
    mock_vector = [0.1] * 384
    mock_model = MagicMock()
    mock_model.encode.return_value = __import__("numpy").array(mock_vector)

    with patch("apps.ml.embedding_service._instance", None):
        with patch("sentence_transformers.SentenceTransformer", return_value=mock_model):
            from apps.ml.embedding_service import EmbeddingService
            # Reset singleton for test isolation
            import apps.ml.embedding_service as svc_module
            svc_module._instance = None

            service = EmbeddingService("all-MiniLM-L6-v2")
            result = service.encode("hello world")

    assert isinstance(result, list)
    assert len(result) == 384
    assert all(isinstance(v, float) for v in result)


def test_get_instance_returns_singleton(settings):
    settings.EMBEDDING_MODEL = "all-MiniLM-L6-v2"

    import apps.ml.embedding_service as svc_module
    svc_module._instance = None

    mock_model = MagicMock()
    mock_model.encode.return_value = __import__("numpy").zeros(384)

    with patch("sentence_transformers.SentenceTransformer", return_value=mock_model):
        a = svc_module.EmbeddingService.get_instance()
        b = svc_module.EmbeddingService.get_instance()
        assert a is b

    svc_module._instance = None
