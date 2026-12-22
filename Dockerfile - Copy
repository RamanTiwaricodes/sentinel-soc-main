FROM python:3.12-slim

# Run as an unprivileged user: a compromised container should not be root.
RUN useradd --create-home sentinel
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN mkdir -p /app/var && chown -R sentinel:sentinel /app
USER sentinel

ENV SENTINEL_HOST=0.0.0.0
ENV SENTINEL_PORT=5050
ENV SENTINEL_DEMO_MODE=1
ENV PYTHONUNBUFFERED=1

EXPOSE 5050
HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5050/healthz')" || exit 1

CMD ["python", "run.py", "demo"]
