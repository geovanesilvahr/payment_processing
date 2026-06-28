# Payment Processing System

MVP de backend para processamento de pagamentos, simulando a arquitetura de fintechs modernas (Stripe, Asaas, Mercado Pago).

## Status do projeto

| Etapa | Descrição | Status |
|-------|-----------|--------|
| 1 | Estrutura + Docker | ✅ Concluída |
| 2 | Django + PostgreSQL + DRF | ✅ Concluída |
| 3 | Modelos e migrations | 🔜 Próxima |
| 4 | Endpoints REST | ⏳ Pendente |
| 5 | RabbitMQ | ⏳ Pendente |
| 6 | Celery + Workers | ⏳ Pendente |
| 7 | Publicar/consumir eventos | ⏳ Pendente |
| 8 | Logs + documentação | ⏳ Pendente |
| 9 | Testes E2E | ⏳ Pendente |

## Arquitetura

```
Cliente → API (Django/DRF) → Service → Repository → PostgreSQL
                              ↓
                         Publisher → RabbitMQ → Workers (Celery)
```

## Estrutura de pastas

```
payment_processing/
├── apps/           # Apps Django por domínio
│   ├── users/
│   ├── accounts/
│   ├── payments/
│   └── notifications/
├── core/           # Infraestrutura compartilhada
│   ├── config/     # Settings, URLs, Celery
│   ├── events/     # Publicação RabbitMQ
│   ├── services/   # Regras de negócio
│   ├── repositories/
│   └── workers/
├── docker/
├── requirements/
└── docker-compose.yml
```

## Como executar

### Pré-requisitos

- Docker e Docker Compose instalados

### Subir o ambiente

```bash
cp .env.example .env
docker compose up --build
```

### Serviços disponíveis

| Serviço | URL |
|---------|-----|
| API | http://localhost:8000 |
| Swagger | http://localhost:8000/api/docs/ |
| RabbitMQ Management | http://localhost:15672 (guest/guest) |
| PostgreSQL | localhost:5432 |

### Migrations

As migrations rodam automaticamente no `entrypoint.sh` ao subir o backend.

Manualmente:

```bash
docker compose exec backend python manage.py migrate
```

## Próximos passos

A **Etapa 3** implementará os modelos `User`, `Account`, `Payment` e `AuditLog` com suas migrations.
