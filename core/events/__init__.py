"""
core/events — camada de publicação de eventos (EDA).

Responsabilidade: publicar mensagens no RabbitMQ quando algo relevante
acontece no domínio (ex.: payment.created).

Por que RabbitMQ (EDA)?
  - Desacopla produtores (API) de consumidores (workers)
  - Permite múltiplos workers reagirem ao mesmo evento
  - Em fintechs: Stripe/Asaas usam filas para não bloquear o cliente

Implementação na Etapa 5.
"""
