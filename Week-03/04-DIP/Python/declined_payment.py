from payment_port import PaymentPort


class DeclinedPayment(PaymentPort):
    def charge(self, cents: int) -> bool:
        return False
