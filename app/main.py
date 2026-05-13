import psycopg2


from pathlib import Path
from extract import extract
from transform import transform
from load import load
from dotenv import load_dotenv
import os

DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": int(os.getenv("DB_PORT")),
    "dbname": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
}

BASE_DIR = Path(__file__).parent.parent
CSV_FILE = BASE_DIR / "data" / "AB_NYC_2019.csv"
SCHEMA_FILE = BASE_DIR / "sql" / "schema.sql"


def create_db_if_not_exists() -> None:
    default_config = {**DB_CONFIG, "dbname": "postgres"}
    conn = psycopg2.connect(**default_config)
    conn.autocommit = True
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT 1 FROM pg_database WHERE datname = %s",
            (DB_CONFIG["dbname"],),
        )
        if not cursor.fetchone():
            cursor.execute(f"CREATE DATABASE {DB_CONFIG['dbname']}")
            print("db created")
        else:
            print("db exists")
    conn.close()


def init_db(conn) -> None:
    """Apply schema.sql to create tables if they don't exist."""
    with open(SCHEMA_FILE, "r") as f:
        schema = f.read()
    with conn.cursor() as cursor:
        cursor.execute(schema)
    conn.commit()
    print("DB init")


def main():
    create_db_if_not_exists()

    conn = psycopg2.connect(**DB_CONFIG)
    with psycopg2.connect(**DB_CONFIG) as conn:
        init_db(conn)
        raw_rows = extract(CSV_FILE)
        data = transform(raw_rows)
        load(data, conn)
    conn.close()
    print("conn closed")


if __name__ == "__main__":
    main()
    print("data pipeline done")
