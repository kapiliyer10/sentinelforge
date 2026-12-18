FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY pyproject.toml README.md ./
COPY src ./src

RUN apt-get update \
    && apt-get install --no-install-recommends --yes passwd \
    && rm -rf /var/lib/apt/lists/* \
    && python -m pip install --no-cache-dir . \
    && useradd --create-home --uid 10001 --shell /usr/sbin/nologin sentinelforge

USER sentinelforge

EXPOSE 8000

CMD ["uvicorn", "sentinelforge.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
