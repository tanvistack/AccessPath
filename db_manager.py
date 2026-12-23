
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_DIR = BASE_DIR / "database"
DATABASE_PATH = DATABASE_DIR / "accesspath.db"

SCHEMA_PATH = DATABASE_DIR / "schema.sql"
SEED_PATH = DATABASE_DIR / "seed_data.sql"


def get_connection():

    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)

    connection.row_factory = sqlite3.Row

    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database():

    connection = get_connection()

    try:
        with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
            schema = file.read()

        connection.executescript(schema)
        connection.commit()

        print("Database initialized successfully.")

    finally:
        connection.close()


def seed_database():

    connection = get_connection()

    try:
        with open(SEED_PATH, "r", encoding="utf-8") as file:
            seed_data = file.read()

        connection.executescript(seed_data)
        connection.commit()

        print("Sample data inserted successfully.")

    finally:
        connection.close()


if __name__ == "__main__":

    initialize_database()
    seed_database()
