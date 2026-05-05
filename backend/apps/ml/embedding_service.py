import logging
import threading
from typing import List

from django.conf import settings

logger = logging.getLogger(__name__)

_lock = threading.Lock()
_instance = None


class EmbeddingService:
    """
    Singleton wrapper around a sentence-transformers model (PyTorch backend).
    The model is loaded exactly once per process, on first use.
    """

    def __init__(self, model_name: str):
        from sentence_transformers import SentenceTransformer
        logger.info("Loading embedding model: %s", model_name)
        self._model = SentenceTransformer(model_name)
        logger.info("Embedding model loaded.")

    def encode(self, text: str) -> List[float]:
        vector = self._model.encode(text, normalize_embeddings=True)
        return vector.tolist()

    def encode_batch(self, texts: List[str]) -> List[List[float]]:
        vectors = self._model.encode(texts, normalize_embeddings=True, batch_size=32)
        return [v.tolist() for v in vectors]

    @classmethod
    def get_instance(cls) -> "EmbeddingService":
        global _instance
        if _instance is None:
            with _lock:
                if _instance is None:
                    model_name = getattr(settings, "EMBEDDING_MODEL", "all-MiniLM-L6-v2")
                    _instance = cls(model_name)
        return _instance
