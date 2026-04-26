import mysql.connector
from mysql.connector import Error


class DatabaseHandler:
    def __init__(self):
        try:
            self.conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",        # XAMPP default - blank password
                database="financedb"
            )
            self.cursor = self.conn.cursor()
        except Error as e:
            print(f"Database Connection Error: {e}")
            raise

    # ── Called by gui.py line 21 ──────────────────────────────────
    def create_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id       INT AUTO_INCREMENT PRIMARY KEY,
                amount   FLOAT        NOT NULL,
                category VARCHAR(100) NOT NULL,
                type     VARCHAR(20)  NOT NULL,
                month    VARCHAR(20)  NOT NULL
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS budgets (
                id           INT AUTO_INCREMENT PRIMARY KEY,
                month        VARCHAR(20) NOT NULL UNIQUE,
                budget_limit FLOAT       NOT NULL
            )
        """)
        self.conn.commit()

    # ── Called by gui.py: self.db.insert_transaction(t) ──────────
    # gui passes a Transaction object, so we read its attributes
    def insert_transaction(self, transaction):
        try:
            self.cursor.execute(
                "INSERT INTO transactions (amount, category, type, month) VALUES (%s, %s, %s, %s)",
                (transaction.amount, transaction.category,
                 transaction.type, transaction.month)
            )
            self.conn.commit()
        except Error as e:
            print(f"Insert Transaction Error: {e}")

    # ── Called by gui.py: self.db.fetch_transactions_by_month(month) ──
    def fetch_transactions_by_month(self, month):
        try:
            self.cursor.execute(
                "SELECT id, amount, category, type, month FROM transactions WHERE month = %s",
                (month,)
            )
            return self.cursor.fetchall()
        except Error as e:
            print(f"Fetch Transactions Error: {e}")
            return []

    # ── Called by gui.py: self.db.delete_transaction_by_id(t_id) ──
    def delete_transaction_by_id(self, transaction_id):
        try:
            self.cursor.execute(
                "DELETE FROM transactions WHERE id = %s", (transaction_id,)
            )
            self.conn.commit()
        except Error as e:
            print(f"Delete Transaction Error: {e}")

    # ── Called by gui.py: self.db.set_budget(month, limit) ───────
    def set_budget(self, month, budget_limit):
        try:
            self.cursor.execute(
                """INSERT INTO budgets (month, budget_limit) VALUES (%s, %s)
                   ON DUPLICATE KEY UPDATE budget_limit = %s""",
                (month, budget_limit, budget_limit)
            )
            self.conn.commit()
        except Error as e:
            print(f"Set Budget Error: {e}")

    # ── Called by gui.py: self.db.get_budget(month) ───────────────
    def get_budget(self, month):
        try:
            self.cursor.execute(
                "SELECT budget_limit FROM budgets WHERE month = %s", (month,)
            )
            result = self.cursor.fetchone()
            return result[0] if result else None
        except Error as e:
            print(f"Get Budget Error: {e}")
            return None

    def close(self):
        if self.conn.is_connected():
            self.cursor.close()
            self.conn.close()
