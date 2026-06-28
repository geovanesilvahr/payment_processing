"""
core/workers — tasks Celery (consumidores de eventos).

Responsabilidade: processar eventos de forma assíncrona em background.
Cada worker é independente e reage ao mesmo evento payment.created.

Workers planejados:
  - Payment Worker  → simula gateway, atualiza status para SUCCESS
  - Email Worker    → simula envio de e-mail
  - Audit Worker    → registra AuditLog

Implementação na Etapa 6.
"""
