"""Production WSGI entry point (e.g. gunicorn -w 1 --threads 8 -b 0.0.0.0:5050 wsgi:app)."""
from __future__ import annotations

from sentinel import config
from sentinel.pipeline import Pipeline
from sentinel.storage import Storage
from sentinel.web.app import create_app

pipeline = Pipeline(Storage(config.DB_PATH))
app = create_app(pipeline)
