from abc import ABC, abstractmethod


class PaymentPort(ABC):
    @abstractmethod
    def pay(self) -> bool:
        pass
