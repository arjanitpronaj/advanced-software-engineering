from reservation import Reservation


class SeatManager:
    def available(self, course):
        return course.seats_left > 0

    def take(self, course):
        course.seats_left -= 1


class Pricing:
    def price(self, plan, course_fee):
        if plan == "PRO":
            return course_fee - 20
        return course_fee


class Payment:
    def charge(self, amount):
        print(f"Duke paguar {amount} EUR...")
        return True


class ReservationStore:
    def __init__(self):
        self.confirmed = []

    def save(self, reservation):
        self.confirmed.append(reservation)
        print(f"Rezervimi u ruajt: {reservation.student_name} - {reservation.course_title}")

    def all(self):
        return self.confirmed


class Notifier:
    def send(self, reservation):
        print(f"Njoftimi u dërgua për {reservation.student_name} ({reservation.total} EUR)")


class ReservationService:
    def __init__(self, seats, pricing, payment, store, notifier):
        self.seats = seats
        self.pricing = pricing
        self.payment = payment
        self.store = store
        self.notifier = notifier

    def reserve(self, student, course):
        if not self.seats.available(course):
            return "FULL"

        total = self.pricing.price(student.plan, course.fee)
        if not self.payment.charge(total):
            return "DECLINED"

        r = Reservation(student.name, course.title, total)
        self.seats.take(course)
        self.store.save(r)
        self.notifier.send(r)
        return "CONFIRMED"