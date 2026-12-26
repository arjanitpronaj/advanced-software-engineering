import sqlite3
from generalstorage import GeneralStorage


class DatabaseStore(GeneralStorage):
    def __init__(self, path="reservations.db"):
        self.db = sqlite3.connect(path)
        self.db.execute("CREATE TABLE IF NOT EXISTS reservations "
                        "(student TEXT, course TEXT, email TEXT, phone TEXT)")

    def contains(self, r):
        row = self.db.execute(
            "SELECT 1 FROM reservations WHERE student = ? AND course = ?",
            (r.student, r.course)).fetchone()
        return row is not None

    def save(self, r):
        self.db.execute("INSERT INTO reservations VALUES (?, ?, ?, ?)",
                        (r.student, r.course, r.email, r.phone))
        self.db.commit()

    def size(self):
        return self.db.execute("SELECT COUNT(*) FROM reservations").fetchone()[0]
