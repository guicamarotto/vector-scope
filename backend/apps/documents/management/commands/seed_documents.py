import random
from django.core.management.base import BaseCommand
from apps.documents.models import Document
from apps.documents.tasks import generate_embedding

SAMPLE_DOCUMENTS = [
    ("Introduction to Transformers", "Transformers are a type of neural network architecture introduced in the paper 'Attention is All You Need'. They rely on self-attention mechanisms to process sequential data in parallel, enabling state-of-the-art results in NLP tasks."),
    ("Vector Databases Explained", "Vector databases store high-dimensional embeddings and enable fast similarity search using algorithms like HNSW and IVFFlat. They are the backbone of modern semantic search and recommendation systems."),
    ("Semantic Search vs Keyword Search", "Keyword search matches exact terms in documents, while semantic search understands the meaning behind a query. Semantic search uses embeddings to find conceptually similar content even when words don't overlap."),
    ("How BERT Works", "BERT (Bidirectional Encoder Representations from Transformers) is a pre-trained NLP model that reads text bidirectionally. It produces contextual word embeddings that capture meaning based on surrounding context."),
    ("Building RAG Systems", "Retrieval-Augmented Generation (RAG) combines a retrieval system with a generative model. A vector store retrieves relevant passages, which are then fed as context to an LLM to produce grounded responses."),
    ("Cosine Similarity for Embeddings", "Cosine similarity measures the angle between two vectors, returning a value between -1 and 1. For normalized embeddings, it is the preferred metric for semantic similarity because it ignores magnitude."),
    ("Celery and Asynchronous Tasks", "Celery is a distributed task queue for Python. It enables background job processing using brokers like Redis or RabbitMQ, decoupling time-consuming operations from the main request cycle."),
    ("PostgreSQL and pgvector", "pgvector is a PostgreSQL extension that adds vector data types and similarity search operators. It supports exact and approximate nearest-neighbor search, making Postgres a viable option for embedding storage."),
    ("Sentence Transformers Library", "Sentence Transformers is a Python library for computing dense vector representations of text. It wraps Hugging Face models and provides an easy interface for semantic similarity tasks."),
    ("Django REST Framework Basics", "Django REST Framework (DRF) is a toolkit for building Web APIs in Django. It provides serializers, viewsets, authentication classes, and pagination out of the box."),
    ("Redis as a Cache Layer", "Redis is an in-memory data store used as a cache to reduce database load. Cache-aside pattern stores query results in Redis with a TTL and returns cached responses for repeated requests."),
    ("HNSW Index for Approximate Search", "Hierarchical Navigable Small World (HNSW) is a graph-based ANN algorithm offering sub-linear query time. It builds a layered graph where higher layers provide long-range connections for fast traversal."),
    ("Machine Learning Model Deployment", "Deploying ML models in production requires considerations like model versioning, latency, memory footprint, and monitoring. Singleton patterns ensure the model loads once per process."),
    ("Attention Mechanism Deep Dive", "The attention mechanism allows neural networks to focus on different parts of the input when producing an output. Scaled dot-product attention computes query-key similarities to weight value vectors."),
    ("Docker Compose for Local Development", "Docker Compose defines multi-service applications in a YAML file. Services share a network, can declare health checks, and can depend on each other, making local environment setup reproducible."),
    ("Python Async with Celery Workers", "Celery workers consume tasks from a queue asynchronously. Workers can be scaled horizontally and configured with concurrency settings to match workload demands."),
    ("Embeddings and Dimensionality", "Embedding models map text to fixed-dimensional vectors. The all-MiniLM-L6-v2 model produces 384-dimensional vectors, balancing quality and computational cost for local workloads."),
    ("Full-Stack Architecture Patterns", "A full-stack application separates concerns into frontend, API layer, business logic, and data layer. Each layer communicates through well-defined interfaces, enabling independent scaling and testing."),
    ("React and TypeScript for SPAs", "React combined with TypeScript enables building type-safe single-page applications. Vite provides fast HMR and a modern build pipeline without configuration overhead."),
    ("Structured Logging Best Practices", "Structured logs output JSON with consistent fields like request_id, duration_ms, and status. This enables log aggregation tools to index, filter, and alert on specific metrics."),
]


class Command(BaseCommand):
    help = "Seed the database with sample documents for testing"

    def add_arguments(self, parser):
        parser.add_argument("--count", type=int, default=20)

    def handle(self, *args, **options):
        count = min(options["count"], len(SAMPLE_DOCUMENTS))
        samples = random.sample(SAMPLE_DOCUMENTS, count)

        created = 0
        for title, content in samples:
            if not Document.objects.filter(title=title).exists():
                doc = Document.objects.create(title=title, content=content)
                generate_embedding.delay(doc.id)
                created += 1
                self.stdout.write(f"  Created: {title}")

        self.stdout.write(self.style.SUCCESS(
            f"\nSeeded {created} documents. Indexing is running asynchronously."
        ))
