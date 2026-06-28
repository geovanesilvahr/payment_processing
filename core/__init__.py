# Importa Celery app para que o Django carregue os workers automaticamente.
from core.config.celery import app as celery_app

__all__ = ("celery_app",)
