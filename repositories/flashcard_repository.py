
from database.connection import get_connection
from domain.entities.flashcard import Flashcard
from domain.enums.slot import Slot
from psycopg import Connection



class FlashcardRepository:

    # Convert database row into a Flashcard object
    @staticmethod
    def _row_to_flashcard(row) -> Flashcard:

        current_slot = next(
            (
                slot for slot in Slot
                if slot.slot_number == row[4]
            ),
            None
        )

        if current_slot is None:
            raise ValueError(f"Invalid slot number: {row[4]}")

        flashcard = Flashcard(
            user_id=row[1],
            current_slot=current_slot,
            created_at=row[5],
            slot_entered_at=row[6],
            question=row[2],
            answer=row[3]
        )

        flashcard.id = row[0]

        return flashcard

    # Add a new flashcard
    def add(self, card: Flashcard) -> Flashcard:

        with get_connection() as conn:

            row = conn.execute(
                """
                INSERT INTO flashcards (
                    user_id,
                    question,
                    answer,
                    current_slot,
                    created_at,
                    slot_entered_at
                )
                VALUES (%s, %s, %s, %s, %s, %s)
                RETURNING id;
                """,
                (
                    card.user_id,
                    card.question,
                    card.answer,
                    card.current_slot.slot_number,
                    card.created_at,
                    card.slot_entered_at
                )
            ).fetchone()

        card.id = row[0]

        return card

    # Delete a flashcard belonging to a user
    def delete(self, user_id: int, card_id: int) -> bool:

        with get_connection() as conn:

            result = conn.execute(
                """
                DELETE FROM flashcards
                WHERE id = %s AND user_id = %s;
                """,
                (card_id, user_id)
            )

            return result.rowcount > 0

    # Update an existing flashcard
    def update(self, card: Flashcard) -> bool:

        with get_connection() as conn:

            result = conn.execute(
                """
                UPDATE flashcards
                SET question = %s,
                    answer = %s,
                    current_slot = %s,
                    slot_entered_at = %s
                WHERE id = %s AND user_id = %s;
                """,
                (
                    card.question,
                    card.answer,
                    card.current_slot.slot_number,
                    card.slot_entered_at,
                    card.id,
                    card.user_id
                )
            )

            return result.rowcount > 0

    # Get flashcards belonging to a specific slot
    def get_by_slot(
        self,
        user_id: int,
        slot_num: int
    ) -> list[Flashcard]:

        with get_connection() as conn:

            rows = conn.execute(
                """
                SELECT id, user_id, question, answer,
                       current_slot, created_at, slot_entered_at
                FROM flashcards
                WHERE user_id = %s AND current_slot = %s
                ORDER BY id;
                """,
                (user_id, slot_num)
            ).fetchall()

        return [
            self._row_to_flashcard(row)
            for row in rows
        ]

    # Get all flashcards belonging to a user
    def get_by_user(self, user_id: int) -> list[Flashcard]:

        with get_connection() as conn:

            rows = conn.execute(
                """
                SELECT id, user_id, question, answer,
                       current_slot, created_at, slot_entered_at
                FROM flashcards
                WHERE user_id = %s
                ORDER BY id;
                """,
                (user_id,)
            ).fetchall()

        return [
            self._row_to_flashcard(row)
            for row in rows
        ]

    # Get a specific flashcard belonging to a user
    def get_by_card(
        self,
        user_id: int,
        card_id: int
    ) -> Flashcard | None:

        with get_connection() as conn:

            row = conn.execute(
                """
                SELECT id, user_id, question, answer,
                       current_slot, created_at, slot_entered_at
                FROM flashcards
                WHERE id = %s AND user_id = %s;
                """,
                (card_id, user_id)
            ).fetchone()

        if row is None:
            return None

        return self._row_to_flashcard(row)

    # Count flashcards in every slot for a user
    def count_by_slot(self, user_id: int) -> dict[Slot, int]:

        counts = {
            slot: 0
            for slot in Slot
        }

        with get_connection() as conn:

            rows = conn.execute(
                """
                SELECT current_slot, COUNT(*)
                FROM flashcards
                WHERE user_id = %s
                GROUP BY current_slot;
                """,
                (user_id,)
            ).fetchall()

        for slot_number, count in rows:

            slot = next(
                (
                    item for item in Slot
                    if item.slot_number == slot_number
                ),
                None
            )

            if slot is None:
                raise ValueError(f"Invalid slot number: {slot_number}")

            counts[slot] = count

        return counts
