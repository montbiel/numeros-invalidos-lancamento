#!/usr/bin/env python3
"""
Testa a conexão com o Postgres usando as variáveis do .env.
Uso: python test_connection.py
"""
import sys

def main():
    from config import settings
    from database import get_connection

    print("Configuração carregada:")
    print(f"  Host: {settings.postgres_host}:{settings.postgres_port}")
    print(f"  User: {settings.postgres_user}")
    print(f"  DB:   {settings.postgres_db}")
    print()

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1 AS ok")
                row = cur.fetchone()
                if row and row["ok"] == 1:
                    print("Conexão OK.")
                    return 0
    except Exception as e:
        print(f"Erro na conexão: {e}", file=sys.stderr)
        return 1

    print("Conexão falhou (resposta inesperada).", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
