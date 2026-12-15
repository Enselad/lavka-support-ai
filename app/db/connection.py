import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv


ENV_FILE = Path(__file__).resolve().parents[2] / ".env"


def _required_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Укажи переменную окружения {name} для подключения к PostgreSQL.")
    return value


def get_connection() -> psycopg.Connection:
    """Open and return a PostgreSQL connection using environment settings."""
    load_dotenv(ENV_FILE)
    return psycopg.connect(
        host=_required_env("POSTGRES_HOST"),
        port=_required_env("POSTGRES_PORT"),
        dbname=_required_env("POSTGRES_DB"),
        user=_required_env("POSTGRES_USER"),
        password=_required_env("POSTGRES_PASSWORD"),
    )


if __name__ == "__main__":
    connection = get_connection()
    try:
        print("connected")
    finally:
        connection.close()
