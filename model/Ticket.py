from dataclasses import dataclass
from datetime import datetime
from enums.PaymentStatus import PaymentStatus
from model.Vehicle import Vehicle

@dataclass
class Ticket:
    ticket_id: str
    entry_time: datetime
    vehicle: Vehicle
    floor_id: str
    spot_id: str
    payment_status: PaymentStatus = PaymentStatus.PENDING