# ============================================================
# Stage 1 — builder: resolve & install dependencies with uv
# ============================================================
FROM ghcr.io/astral-sh/uv:python3.11-bookworm AS builder

WORKDIR /build

COPY pyproject.toml README.md /build/
COPY src /build/src

RUN uv pip install --system --no-cache-dir .

# ============================================================
# Stage 2 — runtime: slim image without build toolchain
# ============================================================
FROM python:3.11-slim-bookworm AS runtime

# Non-root user for security
RUN groupadd --gid 1000 app && \
    useradd --uid 1000 --gid app --create-home app

WORKDIR /app

# Copy installed site-packages & executables from builder
COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=builder /usr/local/bin/uvicorn /usr/local/bin/uvicorn
COPY --from=builder /usr/local/bin/alembic /usr/local/bin/alembic

# Copy application source & alembic config
COPY alembic.ini /app/alembic.ini
COPY alembic /app/alembic
COPY src /app/src

ENV PYTHONPATH=/app/src \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

USER app
EXPOSE 8000

# Run Alembic migrations then start uvicorn
CMD ["sh", "-c", "alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port 8000 --app-dir src"]
