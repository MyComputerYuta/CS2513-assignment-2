class LoanError(Exception):
    """Raised when an item cannot be borrowed, returned, or renewed."""
    pass


class LibraryItem:
    loan_period = 14
    daily_fine = 0.0
    fine_cap = 0.0

    def __init__(self, item_id, title):
        self._validate_text(item_id, "item_id")
        self._validate_text(title, "title")

        self._item_id = item_id
        self._title = title
        self._borrow_date = None
        self._due_date = None

    @staticmethod
    def _validate_text(value, field_name):
        if not isinstance(value, str):
            raise TypeError(f"{field_name} must be a string")
        if not value.strip():
            raise ValueError(f"{field_name} cannot be empty")

    @staticmethod
    def _validate_date(date):
        # bool is a subclass of int, but is not a valid day number here.
        if isinstance(date, bool) or not isinstance(date, int):
            raise TypeError("date must be a positive integer")
        if date <= 0:
            raise ValueError("date must be a positive integer")

    @property
    def item_id(self):
        return self._item_id

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        self._validate_text(value, "title")
        self._title = value

    @property
    def is_on_loan(self):
        return self._borrow_date is not None

    def borrow(self, date):
        self._validate_date(date)

        if self.is_on_loan:
            raise LoanError("Item is already on loan")

        self._borrow_date = date
        self._due_date = date + self.loan_period

    def renew(self):
        if not self.is_on_loan:
            raise LoanError("Cannot renew an item that is not on loan")

        self._due_date += self.loan_period

    def return_item(self, date):
        self._validate_date(date)

        if not self.is_on_loan:
            raise LoanError("Item is not on loan")
        if date < self._borrow_date:
            raise ValueError("Return date cannot be earlier than borrow date")

        days_late = max(0, date - self._due_date)
        fine = min(days_late * self.daily_fine, self.fine_cap)

        self._borrow_date = None
        self._due_date = None
        return round(fine, 2)

    def __str__(self):
        details = f"{self.item_id}: {self.title}"
        if self.is_on_loan:
            details += " [on loan]"
        return details


class Book(LibraryItem):
    loan_period = 14
    daily_fine = 0.20
    fine_cap = 5.00

    def __init__(self, item_id, title, author):
        super().__init__(item_id, title)
        self._validate_text(author, "author")
        self.author = author

    def __str__(self):
        details = f"{self.item_id}: {self.title} by {self.author}"
        if self.is_on_loan:
            details += " [on loan]"
        return details


class DVD(LibraryItem):
    loan_period = 7
    daily_fine = 1.00
    fine_cap = 10.00

    def __init__(self, item_id, title, runtime):
        super().__init__(item_id, title)

        if isinstance(runtime, bool) or not isinstance(runtime, int):
            raise TypeError("runtime must be an integer")
        if not 1 <= runtime <= 600:
            raise ValueError("runtime must be from 1 to 600 minutes")

        self.runtime = runtime

    def __str__(self):
        details = f"{self.item_id}: {self.title} ({self.runtime} min)"
        if self.is_on_loan:
            details += " [on loan]"
        return details