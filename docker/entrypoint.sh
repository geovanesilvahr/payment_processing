#!/bin/bash
# =============================================================================
# Entrypoint — inicialização dos containers
# =============================================================================
# Responsabilidade: aguardar dependências (PostgreSQL), rodar migrations
# e executar o comando passado pelo docker-compose (runserver, celery, etc.).
#
# Em produção, fintechs usam healthchecks + retry antes de aceitar tráfego.
# =============================================================================

set -e

echo "Waiting for PostgreSQL..."

until python -c "
import os, sys, time
import psycopg2
host = os.environ.get('POSTGRES_HOST', 'postgres')
port = os.environ.get('POSTGRES_PORT', '5432')
user = os.environ.get('POSTGRES_USER', 'payment_user')
password = os.environ.get('POSTGRES_PASSWORD', 'payment_pass')
db = os.environ.get('POSTGRES_DB', 'payment_processing')
for i in range(30):
    try:
        conn = psycopg2.connect(host=host, port=port, user=user, password=password, dbname=db)
        conn.close()
        sys.exit(0)
    except psycopg2.OperationalError:
        time.sleep(1)
sys.exit(1)
"; do
  echo "PostgreSQL unavailable - sleeping"
  sleep 2
done

echo "PostgreSQL is up"

echo "Running migrations..."
python manage.py migrate --noinput

echo "Starting: $@"
exec "$@"
