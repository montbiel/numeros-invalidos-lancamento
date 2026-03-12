"""Configurações da API (variáveis de ambiente)."""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Configurações carregadas do ambiente."""

    # URL completa de conexão com o Postgres (ex: postgresql://user:pass@host:port/db)
    database_url: str

    # Nomes das tabelas (use se o seu banco tiver outros nomes ou schema, ex: public.customer)
    postgres_table_customers: str = "customers"
    postgres_table_customer_tags: str = "customer_tags"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
