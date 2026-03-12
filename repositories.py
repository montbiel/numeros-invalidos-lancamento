"""Acesso a dados: números inválidos por campanha e período."""
from datetime import date

from database import get_connection
from config import settings

_TABLE_CUSTOMERS = settings.postgres_table_customers
_TABLE_CUSTOMER_TAGS = settings.postgres_table_customer_tags


def _obter_campanha_id_por_identificador(conn, identificador: str) -> int:
    """
    Recebe um identificador de campanha que pode ser:
    - um ID numérico (ex: "123")
    - o nome da tag da campanha (ex: "trg-es-le13")

    Retorna sempre o ID numérico da campanha.
    """
    ident = identificador.strip()
    if ident.isdigit():
        return int(ident)

    sql = """
        SELECT c.id
        FROM campaigns c
        INNER JOIN tags t ON t.id = c.tag_id
        WHERE t.name LIKE %s
        LIMIT 1
    """
    with conn.cursor() as cur:
        cur.execute(sql, (ident,))
        row = cur.fetchone()
        if row is None:
            raise ValueError("Campanha não encontrada para o identificador informado")
        return int(row["id"])


def buscar_numeros_invalidos(
    campanha: str,
    data_inicio: date,
    data_fim: date,
) -> tuple[int, list[str]]:
    """
    Executa a query base e retorna:
    - o ID da campanha (resolvido a partir de ID ou tag)
    - a lista de wa_id (números inválidos) da campanha no período.
    Usa as tabelas configuradas em POSTGRES_TABLE_CUSTOMERS e POSTGRES_TABLE_CUSTOMER_TAGS.
    """
    query = f"""
        SELECT DISTINCT c.wa_id
        FROM {_TABLE_CUSTOMERS} c
        INNER JOIN {_TABLE_CUSTOMER_TAGS} ct ON c.id = ct.customer_id
        WHERE ct.campaign_id = %s
          AND c.is_phone_valid = false
          AND c.created_at::date >= %s
          AND c.created_at::date <= %s
        ORDER BY c.wa_id
    """
    with get_connection() as conn:
        campanha_id = _obter_campanha_id_por_identificador(conn, campanha)
        with conn.cursor() as cur:
            cur.execute(query, (campanha_id, data_inicio, data_fim))
            rows = cur.fetchall()
            numeros = [str(r["wa_id"]) for r in rows]
            return campanha_id, numeros
