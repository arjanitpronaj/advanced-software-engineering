from notifier import Notifier
from temporary_failure import TemporaryFailure


class RetryNotifier(Notifier):
    def __init__(self, next_notifier, config=None):
        self.next = next_notifier
        self.limit = 1 if config is None else config.max_retries

    def recipient(self, reservation):
        return self.next.recipient(reservation)

    def send(self, to, msg):
        for _ in range(self.limit):
            try:
                return self.next.send(to, msg)
            except TemporaryFailure:
                pass
        # Riprovimi i fundit: gabimi i përcillet thirrësit.
        self.next.send(to, msg)
