from abc import ABC, abstractmethod


class Notifier(ABC):
    @abstractmethod
    def send(self, to: str, msg: str) -> None:
        pass

    def recipient(self, reservation) -> str:
        return reservation.email

    def notify(self, reservation) -> None:
        self.send(self.recipient(reservation), reservation.course)
