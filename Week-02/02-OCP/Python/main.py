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
course = Course("Advanced Software Engineering", 100, 2)

service = ReservationService(
    SeatManager(),
    Pricing(),
    Payment(),
    ReservationStore(),
    Notifier(),
)

status = service.reserve(student, course)
print("Statusi:", status)
print("Vende të mbetura:", course.seats_left)