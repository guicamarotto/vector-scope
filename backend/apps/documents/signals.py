from django.db.models.signals import post_save
from django.dispatch import receiver

from apps.documents.models import Document
from apps.documents.tasks import generate_embedding


@receiver(post_save, sender=Document)
def enqueue_document_indexing(sender, instance: Document, created: bool, **kwargs):
    if not created:
        return
    generate_embedding.delay(instance.id)
