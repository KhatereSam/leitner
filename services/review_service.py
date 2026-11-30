from repositories.flashcard_repository import FlashcardRepository
from domain.enums.slot import Slot
from domain.entities.flashcard import Flashcard
from session import Session

class ReviewService: 

    def __init__(self, session: Session, flashcard_repository: FlashcardRepository):
        self.session = session 
        self.repository = flashcard_repository

    def move_overdue_cards_back(self) -> None:
        pass

    def get_due_cards_summary(self)-> dict[Slot, int]:
        pass

    def get_random_card(self, slot: Slot) -> Flashcard | None:
        pass

    def submit_review(self, card_id: int, is_learned: bool) -> None:
        pass