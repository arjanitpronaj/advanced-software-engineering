from student import Student
from course import Course
from reservation_service import (
    SeatManager,
    Pricing,
    Payment,
    ReservationStore,
    Notifier,
    ReservationService,
)

student = Student("Arjanit", "PRO")
course = Course("Software Engineering", 100, 3)

service = ReservationService(
    SeatManager(),
    Pricing(),
    Payment(),
    ReservationStore(),
    Notifier(),
)

status = service.reserve(student, course)
print("Rezultati:", status)