from domain.entities.flashcard import Flashcard
from domain.enums.slot import Slot
from psycopg import Connection


class FlashcardRepository:

    def __init__(self, connection: Connection):
        self.connection = connection
         

    def add(card: Flashcard) -> Flashcard:
        pass

    def delete(self, user_id: int, card_id: int) -> bool:
        pass

    def update(self, card: Flashcard) -> bool:
        pass

    def get_by_slot(self, user_id: int, slot_num: int) -> list[Flashcard]:
        pass

    def get_by_user(self, user_id: int) -> list[Flashcard]:
        pass

    def get_by_card(self, user_id: int, card_id: int) -> Flashcard | None:
        pass

    def count_by_slot(self, user_id: int) -> dict[Slot, int]:
        pass
    
