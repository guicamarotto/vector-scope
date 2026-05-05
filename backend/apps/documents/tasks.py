import logging
from celery import shared_task
from django.db import transaction

logger = logging.getLogger(__name__)


@shared_task(bind=True, max_retries=3, default_retry_delay=10)
def generate_embedding(self, document_id: int):
    from apps.documents.models import Document, DocumentEmbedding
    from apps.ml.embedding_service import EmbeddingService

    try:
        document = Document.objects.get(pk=document_id)
    except Document.DoesNotExist:
        logger.error("generate_embedding: document not found", extra={"document_id": document_id})
        return

    document.status = Document.Status.INDEXING
    document.save(update_fields=["status"])

    try:
        vector = EmbeddingService.get_instance().encode(document.content)

        with transaction.atomic():
            DocumentEmbedding.objects.update_or_create(
                document=document,
                defaults={"vector": vector},
            )
            document.status = Document.Status.INDEXED
            document.save(update_fields=["status"])

        logger.info("document_indexed", extra={"document_id": document_id})

    except Exception as exc:
        document.status = Document.Status.FAILED
        document.save(update_fields=["status"])
        logger.exception("generate_embedding: failed", extra={"document_id": document_id})
        raise self.retry(exc=exc)
