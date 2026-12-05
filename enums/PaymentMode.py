from enum import Enum, auto

class PaymentMode(Enum):
    CASH = auto()
    UPI = auto()
    CARD = auto()