"""
celery.py — configuração do Celery para workers assíncronos.

Por que Celery?
  - Desacopla processamento pesado da API HTTP
  - Permite escalar workers independentemente
  - Em fintechs, pagamentos nunca bloqueiam a resposta ao cliente

Workers serão implementados na Etapa 6.
"""
import os

from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.config.settings.development")

app = Celery("payment_processing")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()
