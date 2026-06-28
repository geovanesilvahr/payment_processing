"""
settings/development.py — configurações do ambiente de desenvolvimento.

Herdado de base.py com DEBUG habilitado para facilitar depuração local.
"""
from .base import *  # noqa: F401, F403

DEBUG = True
