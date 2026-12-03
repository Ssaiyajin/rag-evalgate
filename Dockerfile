
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    HF_HOME=/home/app/.cache/huggingface \
    PORT=7860

WORKDIR /app

# Install system certificates
RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# Create a non-root application user
RUN useradd --create-home --shell /usr/sbin/nologin app

# Copy application files and runtime data
COPY --chown=app:app src/ ./src/
COPY --chown=app:app configs/ ./configs/
COPY --chown=app:app data/processed/ ./data/processed/

# Prepare model cache directory
RUN mkdir -p /home/app/.cache/huggingface \
    && chown -R app:app /home/app/.cache

USER app

EXPOSE 7860

CMD ["sh", "-c", "uvicorn src.api.app:app --host 0.0.0.0 --port ${PORT:-7860}"]
