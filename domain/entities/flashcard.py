from datetime import date
from domain.enums import Slot

class Flashcard:

    def __init__(self,user_id: int,current_slot: Slot, created_at: date, 
                slot_entered_at: date, question: str, answer: str):
        self.id = None
        self.user_id = user_id
        self.current_slot = current_slot
        self.created_at = created_at
        self.slot_entered_at = slot_entered_at
        self.question = question
        self.answer = answer

    # def add(self):
    #     pass

    # def update(self):
    #     pass

    # def delete(self):
    #     pass

    def move_to_next_slot(self, today: date):
        pass

    def move_to_previous_slot(self, today: date):
        pass