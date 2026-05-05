from django.contrib import admin
from .models import Document, DocumentEmbedding


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "status", "created_at"]
    list_filter = ["status"]
    search_fields = ["title", "content"]
    readonly_fields = ["status", "created_at"]


@admin.register(DocumentEmbedding)
class DocumentEmbeddingAdmin(admin.ModelAdmin):
    list_display = ["id", "document"]
    raw_id_fields = ["document"]
