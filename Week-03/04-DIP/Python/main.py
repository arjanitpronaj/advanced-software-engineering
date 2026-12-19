from booking import Booking
from card import Card
from declined_payment import DeclinedPayment
from student import Student
from reservation_service import ReservationService


def check(ok, message):
    if not ok:
        raise AssertionError(message)


def student_screen(access: Booking):
    return access.reserve(Student("Student1", "STUDENT"))


def main():
    card = Card()
    service = ReservationService(card)
    course = service.course
    store = service.store
    sms = service.notifier
    first = student_screen(service)
    second = service.reserve(Student("Student2", "STANDARD"))
    print("Student1", first, "Student2", second, card.charges)
    check(first == "CONFIRMED" and second == "FULL", "Kapaciteti")
    check(card.charges == [9000] and course.seats == 0, "Pagesa")
    check(len(store.rows) == 1 and store.rows[0].student == "Student1", "Ruajtja")
    check(sms.messages == ["Student1, Java Advanced u konfirmua për 90,00 €"], "SMS")

    declined = ReservationService(DeclinedPayment())
    result = student_screen(declined)
    print("Student1", result, "vende", declined.course.seats,
          "rezervime", len(declined.store.rows), "SMS", len(declined.notifier.messages))
    check(result == "DECLINED" and declined.course.seats == 1
          and not declined.store.rows and not declined.notifier.messages, "Refuzimi")


if __name__ == "__main__":
    main()
