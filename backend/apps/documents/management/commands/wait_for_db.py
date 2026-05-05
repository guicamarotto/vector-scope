import time
import django.db
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Wait for the database to be available"

    def handle(self, *args, **options):
        self.stdout.write("Waiting for database...")
        for attempt in range(30):
            try:
                django.db.connection.ensure_connection()
                self.stdout.write(self.style.SUCCESS("Database ready."))
                return
            except django.db.OperationalError:
                self.stdout.write(f"  attempt {attempt + 1}/30 — retrying in 2s")
                time.sleep(2)
        self.stderr.write(self.style.ERROR("Could not connect to database after 30 attempts."))
        raise SystemExit(1)
