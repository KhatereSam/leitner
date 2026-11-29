from datetime import datetime
class Flashcard:

    def __init__(self,id: int, user_id: int,current_slot: int, created_at: datetime, 
                slot_entered_at: datetime, question: str, answer: str):
        self.id = id
        self.user_id = user_id
        self.current_slot = current_slot
        self.created_at = created_at
        self.slot_entered_at = slot_entered_at
        self.question = question
        self.answer = answer

    def add(self):
        pass

    def update(self):
        pass

    def delete(self):
        pass

    def move(self):
        pass