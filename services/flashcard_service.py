from domain.entities.flashcard import Flashcard
from domain.enums.slot import Slot
from repositories.flashcard_repository import FlashcardRepository
from session import Session

class FlashcardService: 

    def __init__(self, session: Session, flashcard_repository: FlashcardRepository):
        self.session = session 
        self.repository = flashcard_repository

    def add(self, question: str, answer: str) -> Flashcard:
        pass

    def edit_card(self, card_id: int, question: str | None = None, answer: str | None = None) -> Flashcard:
        pass
    
    def delete(self, card_id: int) -> bool:
        pass

    def get_by_slot(self, slot: Slot ) -> list[Flashcard]:
        pass

    def get_all(self) -> list[Flashcard]:
        pass

    def get_box_summary(self) -> dict[Slot, int]:
        pass