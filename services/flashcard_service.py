
from datetime import date
from domain.entities.flashcard import Flashcard
from domain.enums.slot import Slot
from repositories.flashcard_repository import FlashcardRepository
from session import Session


class FlashcardService:

    def __init__(self, session: Session, flashcard_repository: FlashcardRepository):
        self.session = session
        self.flashcard_repository = flashcard_repository

    def add(self, question: str, answer: str) -> Flashcard:

        if not self.session.is_authenticated:
            raise ValueError("User is not logged in")

        if not question.strip() or not answer.strip():
            raise ValueError("Question and answer cannot be empty")

        today = date.today()
        user_id = self.session.current_user.id

        flashcard = Flashcard(
            user_id,
            Slot.SLOT_1,
            today,
            today,
            question.strip(),
            answer.strip()
        )

        return self.flashcard_repository.add(flashcard)

    def edit_card(self, card_id: int, question: str | None = None,
                  answer: str | None = None) -> Flashcard:

        if not self.session.is_authenticated:
            raise ValueError("User is not logged in")

        if question is None and answer is None:
            raise ValueError("At least one field must be provided")

        if question is not None and not question.strip():
            raise ValueError("Question cannot be empty")

        if answer is not None and not answer.strip():
            raise ValueError("Answer cannot be empty")

        user_id = self.session.current_user.id

        flashcard = self.flashcard_repository.get_by_card(user_id, card_id)

        if flashcard is None:
            raise ValueError("Flashcard not found")

        if flashcard.current_slot != Slot.SLOT_1:
            raise ValueError("Only cards in slot 1 can be edited")

        if question is not None:
            question = question.strip()

        if answer is not None:
            answer = answer.strip()

        flashcard.edit(question, answer)

        if not self.flashcard_repository.update(flashcard):
            raise ValueError("Failed to update flashcard")

        return flashcard

    def delete(self, card_id: int) -> bool:

        if not self.session.is_authenticated:
            raise ValueError("User is not logged in")

        user_id = self.session.current_user.id

        flashcard = self.flashcard_repository.get_by_card(user_id, card_id)

        if flashcard is None:
            raise ValueError("Flashcard not found")

        if not self.flashcard_repository.delete(user_id, card_id):
            raise ValueError("Failed to delete flashcard")

        return True

    def get_by_slot(self, slot: Slot) -> list[Flashcard]:

        if not self.session.is_authenticated:
            raise ValueError("User is not logged in")

        user_id = self.session.current_user.id

        return self.flashcard_repository.get_by_slot(
            user_id,
            slot.slot_number
        )

    def get_all(self) -> list[Flashcard]:

        if not self.session.is_authenticated:
            raise ValueError("User is not logged in")

        user_id = self.session.current_user.id

        return self.flashcard_repository.get_by_user(user_id)

    def get_box_summary(self) -> dict[Slot, int]:

        if not self.session.is_authenticated:
            raise ValueError("User is not logged in")

        user_id = self.session.current_user.id

        return self.flashcard_repository.count_by_slot(user_id)
