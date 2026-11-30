from datetime import date, timedelta


class Item:
    def __init__(self, item_id: int, title: str, loan_period_days: int):
        self.item_id = item_id
        self.title = title
        self.loan_period = timedelta(days=loan_period_days)
        self.checked_out_on: date | None = None
        self.due_date: date | None = None

    def check_out(self, date: date) -> bool:
        if self.checked_out_on is not None:
            return False

        self.checked_out_on = date
        self.due_date = date + self.loan_period
        return True

    def check_in(self, date: date) -> float:
        if self.checked_out_on is None or self.due_date is None:
            raise ValueError("This item is not checked out.")

        days_late = max(0, (date - self.due_date).days)
        fine = days_late * self.daily_fine
        self.checked_out_on = None
        self.due_date = None
        return fine

    @property
    def daily_fine(self) -> float:
        raise NotImplementedError

    def display(self) -> None:
        status = f"Checked out; due {self.due_date}" if self.due_date else "Available"
        print(f"ID: {self.item_id} | Title: {self.title} | Status: {status}")


class Book(Item):
    def __init__(self, item_id: int, title: str, author: str):
        super().__init__(item_id, title, loan_period_days=14)
        self.author = author

    @property
    def daily_fine(self) -> float:
        return 0.20

    def display(self) -> None:
        super().display()
        print(f"Author: {self.author}")


class DVD(Item):
    def __init__(self, item_id: int, title: str, length_hours: float):
        super().__init__(item_id, title, loan_period_days=7)
        self.length_hours = length_hours

    @property
    def daily_fine(self) -> float:
        return 1.00

    def display(self) -> None:
        super().display()
        print(f"Length: {self.length_hours} hours")