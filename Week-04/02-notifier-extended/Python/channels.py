from temporary_failure import TemporaryFailure


class Channels:
    def __init__(self, email, sms, config):
        self.email = email
        self.sms = sms
        self.config = config

    def attempt(self, notifier, to, msg):
        try:
            notifier.send(to, msg)
            return True
        except TemporaryFailure:
            return False

    def send(self, r):
        results = []
        if r.mail:
            results.append(self.config.email_enabled
                           and self.attempt(self.email, r.email, r.course))
        if r.sms:
            results.append(self.config.sms_enabled
                           and self.attempt(self.sms, r.phone, r.course))
        if not any(results):
            return "SAVED_UNSENT"
        return "CONFIRMED" if all(results) else "PARTIAL"
