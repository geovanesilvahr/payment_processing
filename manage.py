#!/usr/bin/env python
"""
manage.py — ponto de entrada da aplicação Django.

Responsabilidade: delegar comandos (runserver, migrate, shell) ao Django.
Não contém lógica de negócio.
"""
import os
import sys


def main() -> None:
    """Executa tarefas administrativas do Django."""
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.config.settings.development")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
