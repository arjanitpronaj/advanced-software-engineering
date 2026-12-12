import unittest
from student import Student
from course import Course
from pricing_service import Pricing, StandardPolicy, ProPolicy
from reservation_service import (
    SeatManager,
    Payment,
    ReservationStore,
    Notifier,
    ReservationService,
)


class TestReservationOCP(unittest.TestCase):
    def test_confirmed_reservation(self):
        pricing = Pricing()
        pricing.register("BASIC", StandardPolicy())
        pricing.register("PRO", ProPolicy())

        s = Student("Arjanit", "PRO")
        c = Course("SE", 100, 1)
        store = ReservationStore()

        service = ReservationService(
            SeatManager(),
            pricing,
            Payment(),
            store,
            Notifier(),
        )

        self.assertEqual(service.reserve(s, c), "CONFIRMED")
        self.assertEqual(c.seats_left, 0)
        self.assertEqual(len(store.all()), 1)


if __name__ == "__main__":
    unittest.main()