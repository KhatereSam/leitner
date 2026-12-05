from datetime import date, timedelta
from domain.enums.slot import Slot


class Flashcard:

    def __init__(self, user_id: int, current_slot: Slot, created_at: date,
                 slot_entered_at: date, question: str, answer: str):

        self.id = None
        self.user_id = user_id
        self.current_slot = current_slot
        self.created_at = created_at
        self.slot_entered_at = slot_entered_at
        self.question = question
        self.answer = answer

    @property
    def due_date(self) -> date | None:
        if self.current_slot == Slot.SLOT_6:
            return None
        return self.slot_entered_at + timedelta(days=self.current_slot.interval_days)

    def is_due(self, today: date) -> bool:
        if self.due_date is None:
            return False
        return today >= self.due_date

    def edit(self, question: str | None = None, answer: str | None = None) -> None:
        if question is not None:
            self.question = question

        if answer is not None:
            self.answer = answer

    def move_to_next_slot(self, today: date) -> None:
        if self.current_slot == Slot.SLOT_6:
            return

        for slot in Slot:
            if slot.slot_number == self.current_slot.slot_number + 1:
                self.current_slot = slot
                break

        self.slot_entered_at = today

    def move_to_previous_slot(self, today: date) -> None:
        if self.current_slot == Slot.SLOT_1:
            return

        for slot in Slot:
            if slot.slot_number == self.current_slot.slot_number - 1:
                self.current_slot = slot
                break

        self.slot_entered_at = today