"""Unit tests for library.py (CS2513 Assignment 2).

Part 1: write your tests here, working only from the requirements document.
There is no library.py yet, so running this file will fail with an import
error until Part 2. That is expected.

Run with:  python -m unittest -v test_library
"""
import unittest

from library import LoanError, LibraryItem, Book, DVD


class TestBook(unittest.TestCase):

    def setUp(self):
        # A valid Book, created fresh before every test in this class.
        self.book = Book("B-17", "Dubliners", "James Joyce")

    # Worked example. Covers R4: is_on_loan is False when an item is created.
    def test_new_book_is_not_on_loan(self):
        self.assertFalse(self.book.is_on_loan)

    # R8
    def test_book_inherits_library_item(self):
        self.assertTrue(issubclass(Book, LibraryItem))

    def test_non_string_author_raises_type_error(self):
        with self.assertRaises(TypeError):
            Book("B001", "Harry Potter", 123)
    
    def test_empty_author_raises_value_error(self):
        with self.assertRaises(ValueError):
            Book("B001", "Harry Potter", "")

    def test_all_space_author_raises_value_error(self):
        with self.assertRaises(ValueError):
            Book("B001", "Harry Potter", "   ")

    # R9
    def test_book_returned_one_day_late_is_fined_20_cent(self):
        self.book.borrow(1)
        fine = self.book.return_item(16)
        self.assertEqual(fine, 0.20)

    def test_book_just_below_loan_fine_cap_is_4_euro_80_cent(self):
        self.book.borrow(1)
        fine = self.book.return_item(39)
        self.assertEqual(fine, 4.80)

    def test_book_loan_fine_cap_is_5_euro(self):
        self.book.borrow(1)
        fine = self.book.return_item(40)
        self.assertEqual(fine, 5.00)
                 
    # R7
    def test_book_returned_in_loan_time_has_no_fine(self):
        self.book.borrow(1)
        fine = self.book.return_item(15)
        self.assertEqual(fine, 0)

    # R12
    def test_book_str_format(self):
        self.assertEqual(str(self.book), self.book.item_id + ": " + self.book.title + " by " + self.book.author)
        self.book.borrow(1)
        self.assertEqual(str(self.book), self.book.item_id + ": " + self.book.title + " by " + self.book.author + " [on loan]")

    # R13
    def test_book_returned_in_29_days_renewed_once_should_be_fined_20_cent(self):
        self.book.borrow(1)
        self.book.renew()
        fine = self.book.return_item(30)
        self.assertEqual(fine, 0.20)   

class TestDVD(unittest.TestCase):

    def setUp(self):
        self.dvd = DVD("D-17", "Shining", 200)

    # R10
    def test_dvd_runtime_is_integer(self):
        with self.assertRaises(TypeError):
            DVD("D-17", "Shining", "200")

    def test_dvd_runtime_is_from_1_to_600_inclusive(self):
        with self.assertRaises(ValueError):
            DVD("D-17", "Shining", 0)

        with self.assertRaises(ValueError):
            DVD("D-17", "Shining", 601)

        DVD("D-17", "Shining", 1)
        DVD("D-17", "Shining", 600)

    # R11
    def test_dvd_returned_one_day_late_is_fined_1_euro(self):
        self.dvd.borrow(1)
        fine = self.dvd.return_item(9)
        self.assertEqual(fine, 1.00)

    def test_dvd_just_below_loan_fine_cap_is_9_euro(self):
        self.dvd.borrow(1)
        fine = self.dvd.return_item(17)
        self.assertEqual(fine, 9.00)

    def test_dvd_loan_fine_cap_is_10_euro(self):
        self.dvd.borrow(1)
        fine = self.dvd.return_item(18)
        self.assertEqual(fine, 10.00)
                 
    # R7
    def test_dvd_returned_in_loan_time_has_no_fine(self):
        self.dvd.borrow(1)
        fine = self.dvd.return_item(8)
        self.assertEqual(fine, 0)

    # R12
    def test_dvd_str_format(self):
        self.assertEqual(str(self.dvd), self.dvd.item_id + ": " + self.dvd.title + " (" + str(self.dvd.runtime) + " min)")
        self.dvd.borrow(1)
        self.assertEqual(str(self.dvd), self.dvd.item_id + ": " + self.dvd.title + " (" + str(self.dvd.runtime) + " min) [on loan]")

    # R13
    def test_dvd_returned_in_15_days_renewed_once_should_be_fined_1_euro(self):
        self.dvd.borrow(1)
        self.dvd.renew()
        fine = self.dvd.return_item(16)
        self.assertEqual(fine, 1.00)
# Add your own test classes and methods below.

class TestLoanError(unittest.TestCase):

    # R1
    def test_loan_error_inherits_exception(self):
        self.assertTrue(issubclass(LoanError, Exception))


class TestLibraryItem(unittest.TestCase):

    def setUp(self):
        self.item = LibraryItem("B001", "Harry Potter")

    # R2
    def test_non_string_item_id_raises_type_error(self):
        with self.assertRaises(TypeError):
            LibraryItem(123, "Harry Potter")

    def test_non_string_title_raises_type_error(self):
        with self.assertRaises(TypeError):
            LibraryItem("B001", 123)
    
    def test_empty_item_id_raises_value_error(self):
        with self.assertRaises(ValueError):
            LibraryItem("", "Harry Potter")

    def test_empty_title_raises_value_error(self):
        with self.assertRaises(ValueError):
            LibraryItem("B001", "")

    def test_all_space_item_id_raises_value_error(self):
        with self.assertRaises(ValueError):
            LibraryItem("   ", "Harry Potter")

    def test_all_space_title_raises_value_error(self):
        with self.assertRaises(ValueError):
            LibraryItem("B001", "   ")

    # R3
    def test_item_id_is_read_only(self):

        with self.assertRaises(AttributeError):
            self.item.item_id = "B002"

    def test_title_setter_uses_constructor_validation(self):

        self.item.title = "Lord of the Rings"
        self.assertEqual(self.item.title, "Lord of the Rings")

        with self.assertRaises(TypeError):
            self.item.title = 123

        with self.assertRaises(ValueError):
            self.item.title = ""

        with self.assertRaises(ValueError):
            self.item.title = "   "

    # R4
    def test_is_on_loan_defauts_to_false(self):
        self.assertFalse(self.item.is_on_loan)

    def test_is_on_loan_read_only(self):

        with self.assertRaises(AttributeError):
            self.item.is_on_loan = True

    #R5
    def test_borrow_day_raises_type_error(self):

        with self.assertRaises(TypeError):
            self.item.borrow("123")

    def test_borrow_day_raises_value_error(self):

        with self.assertRaises(ValueError):
            self.item.borrow(0)

        with self.assertRaises(ValueError):
            self.item.borrow(-1)

    def test_borrow_is_on_loan_true(self):
        self.item.borrow(1)
        self.assertTrue(self.item.is_on_loan)

    def test_borrow_not_on_loan(self):
        self.item.borrow(1)
        
        with self.assertRaises(LoanError):
            self.item.borrow(1)

    # R6
    def test_return_item_day_raises_type_error(self):
        self.item.borrow(1)

        with self.assertRaises(TypeError):
            self.item.return_item("123")

    def test_return_item_day_raises_value_error(self):
        self.item.borrow(1)

        with self.assertRaises(ValueError):
            self.item.return_item(0)

        with self.assertRaises(ValueError):
            self.item.return_item(-1)

    def test_return_item_day_earlier_than_borrow_raise_value_error(self):
        self.item.borrow(2)
        with self.assertRaises(ValueError):
            self.item.return_item(1)

    def test_return_item_is_on_loan_false(self):
        self.item.borrow(1)
        self.item.return_item(1)
        self.assertFalse(self.item.is_on_loan)

    def test_return_item_not_on_loan(self):
        
        with self.assertRaises(LoanError):
            self.item.return_item(1)

    def test_return_item_fine_has_two_decimal_places(self):
        self.item.borrow(1)
        fine = self.item.return_item(1)

        self.assertIsInstance(fine, float)
        self.assertEqual(fine, round(fine, 2))

    # R13
    def test_renew_not_on_loan(self):
        
        with self.assertRaises(LoanError):
            self.item.renew()

# One behaviour per test, and a name that says what is being checked.


if __name__ == "__main__":
    unittest.main()
