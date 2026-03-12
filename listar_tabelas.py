#!/usr/bin/env python3
"""Lista tabelas do banco (schemas public e outros) para conferir nomes e conexão."""
import sys

from database import get_connection

def main():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT table_schema, table_name
                FROM information_schema.tables
                WHERE table_schema NOT IN ('pg_catalog', 'information_schema')
                ORDER BY table_schema, table_name
            """)
            rows = cur.fetchall()
    if not rows:
        print("Nenhuma tabela encontrada (ou banco vazio).")
        return 0
    print("Tabelas no banco:")
    for r in rows:
        schema, name = r["table_schema"], r["table_name"]
        print(f"  {schema}.{name}")
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(f"Erro: {e}", file=sys.stderr)
        sys.exit(1)
