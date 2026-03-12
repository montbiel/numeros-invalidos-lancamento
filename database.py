"""Conexão com o banco de dados Postgres."""
import psycopg2
from psycopg2.extras import RealDictCursor
from contextlib import contextmanager

from config import settings


@contextmanager
def get_connection():
    """Context manager para obter uma conexão com o Postgres."""
    conn = psycopg2.connect(
        settings.database_url,
        cursor_factory=RealDictCursor,
    )
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
