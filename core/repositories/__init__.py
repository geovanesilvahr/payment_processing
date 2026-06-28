"""
core/repositories — camada de acesso a dados.

Responsabilidade: encapsular queries e persistência no PostgreSQL.
Services nunca acessam o ORM diretamente.

Por que Repository?
  - Isola o banco do restante do sistema
  - Facilita troca de persistência (ex.: cache, read replicas)
  - Em fintechs: separação clara entre leitura e escrita

Implementação na Etapa 3/4.
"""
