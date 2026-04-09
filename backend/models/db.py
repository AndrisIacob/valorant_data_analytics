"""
Database connection helper.
"""
import os
import psycopg2
import psycopg2.extras


def get_connection():
    """Return a new psycopg2 connection using environment variables."""
    return psycopg2.connect(
        host=os.getenv("POSTGRES_HOST", "localhost"),
        port=int(os.getenv("POSTGRES_PORT", 5432)),
        dbname=os.getenv("POSTGRES_DB", "valorant_analytics"),
        user=os.getenv("POSTGRES_USER", "valorant_user"),
        password=os.getenv("POSTGRES_PASSWORD", "changeme"),
    )


def query(sql, params=None):
    """Execute a SELECT and return all rows as a list of dicts."""
    conn = get_connection()
    try:
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
            cur.execute(sql, params)
            return cur.fetchall()
    finally:
        conn.close()


def execute(sql, params=None):
    """Execute an INSERT / UPDATE / DELETE statement."""
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(sql, params)
        conn.commit()
    finally:
        conn.close()
