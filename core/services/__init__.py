"""
core/services — camada de regras de negócio.

Responsabilidade: orquestrar operações do domínio.
Toda regra de negócio fica aqui — Views apenas delegam.

Por que Services?
  - Single Responsibility: Views cuidam de HTTP, Services cuidam de negócio
  - Testabilidade: services são testados sem HTTP
  - Reutilização: mesma lógica para API, CLI, workers

Implementação na Etapa 4.
"""
