from strategy.payment.PaymentStrategy import PaymentStrategy

class UpiPayment(PaymentStrategy):
    def process_payment(self, ticket, amount):
        print(f"Paid ₹{amount} for ticket {ticket.ticket_id} via UPI.")
        return True