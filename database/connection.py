
import os
import psycopg

from dotenv import load_dotenv
from psycopg import Connection

load_dotenv()


def get_connection(dbname: str | None = None) -> Connection:

    database_name = dbname or os.getenv("DB_NAME")

    connection = psycopg.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "5432")),
        dbname=database_name,
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    return connection
