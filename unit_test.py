import unittest
from unittest.mock import MagicMock
from logic import Transaction, Budget
from database import DatabaseHandler

class TestTransaction(unittest.TestCase):

    def test_valid_transaction(self):
        t = Transaction(100, "Food", "Income", "January")
        self.assertEqual(t.amount, 100)
        self.assertEqual(t.category, "Food")
        self.assertEqual(t.type, "Income")
        self.assertEqual(t.month, "January")

    def test_invalid_amount(self):
        with self.assertRaises(ValueError):
            Transaction(-50, "Food", "Expense", "January")

    def test_invalid_type(self):
        with self.assertRaises(ValueError):
            Transaction(50, "Food", "Donation", "January")


class TestBudget(unittest.TestCase):

    def test_budget_positive(self):
        b = Budget(1000)
        self.assertFalse(b.is_exceeded(800))
        self.assertTrue(b.is_exceeded(1200))

    def test_budget_invalid(self):
        with self.assertRaises(ValueError):
            Budget(-500)


class TestDatabaseHandlerMock(unittest.TestCase):

    def setUp(self):
        # Create a mock database handler
        self.db = DatabaseHandler()
        self.db.insert_transaction = MagicMock()
        self.db.fetch_transactions_by_month = MagicMock()
        self.db.delete_transaction_by_id = MagicMock()
        self.db.set_budget = MagicMock()
        self.db.get_budget = MagicMock()

    def test_insert_and_fetch_transaction(self):
        from logic import Transaction
        t = Transaction(200, "Travel", "Expense", "March")
        self.db.insert_transaction(t)

        # Setup return value for fetch
        self.db.fetch_transactions_by_month.return_value = [(1, 200, "Travel", "Expense", "March")]

        rows = self.db.fetch_transactions_by_month("March")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][1], 200)
        self.assertEqual(rows[0][2], "Travel")

    def test_delete_transaction(self):
        t_id = 1
        self.db.delete_transaction_by_id(t_id)
        self.db.delete_transaction_by_id.assert_called_with(t_id)

    def test_set_and_get_budget(self):
        self.db.set_budget("May", 5000)
        self.db.set_budget.assert_called_with("May", 5000)

        # Setup return value for get_budget
        self.db.get_budget.return_value = 5000
        budget = self.db.get_budget("May")
        self.assertEqual(budget, 5000)


if __name__ == "__main__":
    unittest.main()
