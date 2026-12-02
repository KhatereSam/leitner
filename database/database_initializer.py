
import os

from dotenv import load_dotenv
from psycopg import Connection, sql

from database.connection import get_connection

load_dotenv()


class DatabaseInitializer:

    def connect(self) -> Connection:
        """
        Connect to the project database.
        """
        return get_connection()

    def create_database_if_not_exists(self) -> None:

        db_name = os.getenv("DB_NAME")

        if not db_name:
            raise ValueError("DB_NAME is not configured")

        database_created = False

        # Connect to the default PostgreSQL database
        with get_connection("postgres") as conn:

            # CREATE DATABASE must run outside a transaction
            conn.autocommit = True

            result = conn.execute(
                """
                SELECT 1
                FROM pg_database
                WHERE datname = %s
                """,
                (db_name,)
            ).fetchone()

            if result is None:

                conn.execute(
                    sql.SQL("CREATE DATABASE {}").format(
                        sql.Identifier(db_name)
                    )
                )

                database_created = True

                print("Database created successfully!")

            else:
                print("Database already exists. No changes made.")

        # Create tables only when the database is new
        if database_created:
            self.create_tables()

    def create_tables(self) -> None:

        with self.connect() as conn:

            conn.execute(
                """
                CREATE TABLE users (

                    id SERIAL PRIMARY KEY,

                    username VARCHAR(50) NOT NULL UNIQUE,

                    password_hash TEXT NOT NULL

                );
                """
            )

            conn.execute(
                """
                CREATE TABLE flashcards (

                    id SERIAL PRIMARY KEY,

                    user_id INTEGER NOT NULL,

                    question TEXT NOT NULL,

                    answer TEXT NOT NULL,

                    current_slot SMALLINT NOT NULL
                        CHECK (current_slot BETWEEN 1 AND 6),

                    created_at DATE NOT NULL,

                    slot_entered_at DATE NOT NULL,

                    CONSTRAINT fk_user
                        FOREIGN KEY (user_id)
                        REFERENCES users(id)
                        ON DELETE CASCADE

                );
                """
            )

            conn.execute(
                """
                CREATE INDEX idx_flashcards_user_slot
                ON flashcards(user_id, current_slot);
                """
            )

            print("Tables created successfully!")
