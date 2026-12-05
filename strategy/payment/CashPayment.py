from strategy.payment.PaymentStrategy import PaymentStrategy

class CashPayment(PaymentStrategy):
    def process_payment(self, ticket, amount):
        print(f"Paid ₹{amount} for ticket {ticket.ticket_id} via Cash.")
        return True