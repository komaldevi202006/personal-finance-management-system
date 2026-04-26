class Transaction:
    VALID_TYPES = ["Income", "Expense"]
    VALID_CATEGORIES = ["Food", "Travel", "Utilities", "Shopping", "Other"]

    def __init__(self, amount, category, t_type, month):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if t_type not in Transaction.VALID_TYPES:
            raise ValueError("Invalid transaction type")
        if category not in Transaction.VALID_CATEGORIES:
            raise ValueError("Invalid category")

        self.amount = amount
        self.category = category
        self.type = t_type
        self.month = month

    def is_income(self):
        return self.type == "Income"

    def is_expense(self):
        return self.type == "Expense"


class Budget:
    def __init__(self, limit):
        if limit <= 0:
            raise ValueError("Budget must be positive")
        self.limit = limit

    def is_exceeded(self, expense):
        return expense > self.limit

    def remaining(self, expense):
        """Return remaining budget after expenses"""
        return max(0, self.limit - expense)

    def over_by(self, expense):
        """Return amount by which budget is exceeded, 0 if within budget"""
        return max(0, expense - self.limit)

# Optional utility functions for summaries
def calculate_summary(transactions):
    """Given a list of Transaction objects, return income, expense, savings"""
    income = sum(t.amount for t in transactions if t.is_income())
    expense = sum(t.amount for t in transactions if t.is_expense())
    savings = income - expense
    return income, expense, savings
