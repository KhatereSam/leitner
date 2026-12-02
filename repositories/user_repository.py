
from database.connection import get_connection
from domain.entities.user import User
<<<<<<< HEAD
from psycopg import Connection
=======


>>>>>>> oraz
class UserRepository:

    def __init__(self, connection: Connection):
        self.connection = connection
         

    def add(self, user: User) -> User:

        with get_connection() as conn:

            row = conn.execute(
                """
                INSERT INTO users (username, password_hash)
                VALUES (%s, %s)
                RETURNING id;
                """,
                (user.username, user.password_hash)
            ).fetchone()

        user.id = row[0]

        return user

    def get_by_username(self, username: str) -> User | None:

        with get_connection() as conn:

            row = conn.execute(
                """
                SELECT id, username, password_hash
                FROM users
                WHERE username = %s;
                """,
                (username,)
            ).fetchone()

        if row is None:
            return None

        user = User(
            username=row[1],
            password_hash=row[2]
        )

        user.id = row[0]

        return user

    def get_by_id(self, user_id: int) -> User | None:

        with get_connection() as conn:

            row = conn.execute(
                """
                SELECT id, username, password_hash
                FROM users
                WHERE id = %s;
                """,
                (user_id,)
            ).fetchone()

        if row is None:
            return None

        user = User(
            username=row[1],
            password_hash=row[2]
        )

        user.id = row[0]

        return user
