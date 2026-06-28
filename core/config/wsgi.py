"""
wsgi.py — interface WSGI para servidores de produção (Gunicorn, uWSGI).
"""
import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.config.settings.development")

application = get_wsgi_application()
