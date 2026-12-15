import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv
from pgvector.psycopg import register_vector


ENV_FILE = Path(__file__).resolve().parents[2] / ".env"


def _required_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"Укажи переменную окружения {name} "
            "для подключения к PostgreSQL."
        )
    return value


def get_connection() -> psycopg.Connection:
    load_dotenv(ENV_FILE)

    connection = psycopg.connect(
        host=_required_env("POSTGRES_HOST"),
        port=_required_env("POSTGRES_PORT"),
        dbname=_required_env("POSTGRES_DB"),
        user=_required_env("POSTGRES_USER"),
        password=_required_env("POSTGRES_PASSWORD"),
    )

    try:
        register_vector(connection)
    except Exception:
        connection.close()
        raise

    return connection


if __name__ == "__main__":
    with get_connection() as connection:
        print("connected")