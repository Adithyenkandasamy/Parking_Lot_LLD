from enums.PaymentMode import PaymentMode
from strategy.payment.CardPayment import CardPayment
from strategy.payment.CashPayment import CashPayment
from strategy.payment.UpiPayment import UpiPayment

class PaymentStrategyFactory:
    _PAYMENT_MAP = {
        PaymentMode.CASH: CashPayment,
        PaymentMode.UPI: UpiPayment,
        PaymentMode.CARD: CardPayment,
    }

    @staticmethod
    def get(mode):
        cls = PaymentStrategyFactory._PAYMENT_MAP.get(mode)
        if cls is None:
            raise ValueError(f"Unknown payment mode: {mode}")
        return cls()