from strategy.payment.PaymentStrategy import PaymentStrategy

class CardPayment(PaymentStrategy):
    def process_payment(self, ticket, amount):
        print(f"Paid ₹{amount} for ticket {ticket.ticket_id} via Card.")
        return True