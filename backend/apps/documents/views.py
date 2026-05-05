import time
import logging
from rest_framework import generics, status
from rest_framework.response import Response
from .models import Document
from .serializers import DocumentSerializer, DocumentCreateSerializer

logger = logging.getLogger(__name__)


class DocumentListCreateView(generics.ListCreateAPIView):
    queryset = Document.objects.all()

    def get_serializer_class(self):
        if self.request.method == "POST":
            return DocumentCreateSerializer
        return DocumentSerializer

    def create(self, request, *args, **kwargs):
        start = time.monotonic()
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        document = serializer.save()

        duration_ms = round((time.monotonic() - start) * 1000, 2)
        logger.info(
            "document_created",
            extra={"document_id": document.id, "duration_ms": duration_ms},
        )

        return Response(
            DocumentSerializer(document).data,
            status=status.HTTP_201_CREATED,
        )
