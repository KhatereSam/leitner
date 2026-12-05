
from repositories.flashcard_repository import FlashcardRepository
from domain.enums.slot import Slot
from domain.entities.flashcard import Flashcard
from session import Session
from datetime import date
from random import choice


class ReviewService:

    def __init__(self, session: Session, flashcard_repository: FlashcardRepository):
        self.session = session
        self.flashcard_repository = flashcard_repository

    def move_overdue_cards_back(self) -> None:

        if not self.session.is_authenticated:
            raise ValueError("User is not logged in")

        user_id = self.session.current_user.id
        cards = self.flashcard_repository.get_by_user(user_id)
        today = date.today()

        for card in cards:
            if card.is_due(today):
                overdue_days = (today - card.due_date).days

                if overdue_days > 2 and card.current_slot != Slot.SLOT_1:
                    card.move_to_previous_slot(today)

                    if not self.flashcard_repository.update(card):
                        raise ValueError("Failed to update flashcard")

    def get_due_cards_summary(self) -> dict[Slot, int]:

        if not self.session.is_authenticated:
            raise ValueError("User is not logged in")

        user_id = self.session.current_user.id
        cards = self.flashcard_repository.get_by_user(user_id)

        summary = {
            slot: 0
            for slot in Slot
            if slot != Slot.SLOT_6
        }

        today = date.today()

        for card in cards:
            if card.is_due(today):
                summary[card.current_slot] += 1

        return summary

    def get_random_card(self, slot: Slot) -> Flashcard | None:

        if not self.session.is_authenticated:
            raise ValueError("User is not logged in")

        if slot == Slot.SLOT_6:
            raise ValueError("Slot 6 cannot be reviewed")

        user_id = self.session.current_user.id

        cards = self.flashcard_repository.get_by_slot(
            user_id,
            slot.slot_number
        )

        today = date.today()

        due_cards = [
            card for card in cards
            if card.is_due(today)
        ]

        if not due_cards:
            return None

        return choice(due_cards)

    def submit_review(self, card_id: int, is_learned: bool) -> None:

        if not self.session.is_authenticated:
            raise ValueError("User is not logged in")

        user_id = self.session.current_user.id

        card = self.flashcard_repository.get_by_card(user_id, card_id)

        if card is None:
            raise ValueError("Flashcard not found")

        if card.current_slot == Slot.SLOT_6:
            raise ValueError("Slot 6 cards cannot be reviewed")

        today = date.today()

        if not card.is_due(today):
            raise ValueError("Flashcard is not due for review")

        if is_learned:
            card.move_to_next_slot(today)

            if not self.flashcard_repository.update(card):
                raise ValueError("Failed to update flashcard")
