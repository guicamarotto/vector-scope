#!/bin/sh
set -e

echo "Waiting for database..."
python manage.py wait_for_db

if [ "${RUN_MIGRATIONS:-true}" = "true" ]; then
	echo "Running migrations..."
	python manage.py migrate --noinput
else
	echo "Skipping migrations (RUN_MIGRATIONS=${RUN_MIGRATIONS})."
fi

echo "Starting service..."
exec "$@"
