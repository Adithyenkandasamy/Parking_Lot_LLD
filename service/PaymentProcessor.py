from enums.PaymentStatus import PaymentStatus

class PaymentProcessor:
    def __init__(self, strategy):
        self.strategy = strategy

    def pay(self, ticket, amount):
        success = self.strategy.process_payment(ticket, amount)
        if success:
            ticket.payment_status = PaymentStatus.SUCCESS
        else:
            ticket.payment_status = PaymentStatus.FAILED
            print(f"Payment failed for ticket: {ticket.ticket_id}")
        return success