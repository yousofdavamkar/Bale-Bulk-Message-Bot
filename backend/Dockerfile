FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY pyproject.toml ./
COPY app ./app
COPY alembic ./alembic
COPY alembic.ini ./alembic.ini

RUN set -eux; \
        for attempt in 1 2 3 4 5; do \
            pip install --no-cache-dir --retries 10 --timeout 120 . && break; \
            echo "pip install failed on attempt ${attempt}; retrying..."; \
            sleep 5; \
        done

EXPOSE 8000

# Wait for PostgreSQL, run migrations, then start the API.
CMD ["sh", "-c", "python - <<'PY'\nimport os\nimport time\nimport psycopg\n\ndsn = os.environ.get('POSTGRES_DSN', 'postgresql+psycopg://postgres:postgres@db:5432/bale_bulk_message_bot')\nif dsn.startswith('postgresql+psycopg://'):\n    dsn = 'postgresql://' + dsn.split('://', 1)[1]\n\nlast_error = None\nfor attempt in range(1, 61):\n    try:\n        with psycopg.connect(dsn, connect_timeout=3):\n            print('Database is ready')\n            break\n    except Exception as exc:\n        last_error = exc\n        print(f'Waiting for database ({attempt}/60): {exc}')\n        time.sleep(2)\nelse:\n    raise SystemExit(f'Database did not become ready: {last_error}')\nPY\nalembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port 8000"]
