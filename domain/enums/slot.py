from enum import Enum

class Slot(Enum):
    def __init__(self, slot_number: int, interval_days: int | None  ):
        self.slot_number = slot_number
        self.interval_days = interval_days
         
    SLOT_1 = (1, 1)
    SLOT_2 = (2, 3)
    SLOT_3 = (3, 7)
    SLOT_4 = (4, 14)
    SLOT_5 = (5, 30)
    SLOT_6 = (6, None)
