import tkinter as tk
from tkinter import messagebox, ttk
import matplotlib.pyplot as plt
from logic import Transaction, Budget
from database import DatabaseHandler

MONTHS = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
]

class GUIManager:

    def __init__(self, root):
        self.root = root
        self.root.title("Personal Finance Management System")
        self.root.geometry("900x650")

        # Database
        self.db = DatabaseHandler()
        self.db.create_tables()

        self._setup_ui()
        self.refresh()

    # ---------- UI Setup ----------
    def _setup_ui(self):
        self._setup_title()
        self._setup_input_frame()
        self._setup_budget_frame()
        self._setup_summary_frame()
        self._setup_treeview()
        self._setup_delete_button()

    def _setup_title(self):
        tk.Label(
            self.root,
            text="Personal Finance Manager",
            font=("Segoe UI", 18, "bold"),
            bg="#2c3e50",
            fg="white",
            pady=10
        ).pack(fill=tk.X)

    def _setup_input_frame(self):
        frame = tk.Frame(self.root, padx=20, pady=15)
        frame.pack(fill=tk.X)

        tk.Label(frame, text="Amount").grid(row=0, column=0)
        tk.Label(frame, text="Category").grid(row=1, column=0)
        tk.Label(frame, text="Type").grid(row=2, column=0)
        tk.Label(frame, text="Month").grid(row=3, column=0)

        self.amount = tk.Entry(frame)
        self.amount.grid(row=0, column=1)

        self.category = tk.StringVar(value="Food")
        tk.OptionMenu(frame, self.category,
                      "Food","Travel","Utilities","Shopping","Other").grid(row=1, column=1)

        self.type_var = tk.StringVar(value="Income")
        tk.OptionMenu(frame, self.type_var,
                      "Income","Expense").grid(row=2, column=1)

        self.month_var = tk.StringVar(value="January")
        tk.OptionMenu(frame, self.month_var, *MONTHS).grid(row=3, column=1)

        tk.Button(
            frame,
            text="Add Transaction",
            bg="#27ae60",
            fg="white",
            command=self.add_transaction
        ).grid(row=4, column=0, columnspan=2, pady=10)

    def _setup_budget_frame(self):
        frame = tk.Frame(self.root, padx=20)
        frame.pack(fill=tk.X)

        tk.Label(frame, text="Set Monthly Budget").grid(row=0, column=0)
        self.budget_entry = tk.Entry(frame)
        self.budget_entry.grid(row=0, column=1)

        tk.Button(frame, text="Set Budget", command=self.set_budget).grid(row=0, column=2)

    def _setup_summary_frame(self):
        frame = tk.Frame(self.root, padx=20, pady=10)
        frame.pack(fill=tk.X)

        tk.Label(frame, text="View Summary for Month").pack(side=tk.LEFT)
        self.summary_month = tk.StringVar(value="January")
        tk.OptionMenu(frame, self.summary_month, *MONTHS).pack(side=tk.LEFT)

        tk.Button(frame, text="Show Summary", command=lambda: self.refresh(show_message=True)).pack(side=tk.LEFT, padx=5)
        tk.Button(frame, text="Show Chart", command=self.show_chart).pack(side=tk.LEFT)

        self.summary_label = tk.Label(self.root, font=("Segoe UI", 11))
        self.summary_label.pack()

    def _setup_treeview(self):
        self.tree = ttk.Treeview(
            self.root,
            columns=("ID","Amount","Category","Type","Month"),
            show="headings",
            height=10
        )
        for col in ("ID","Amount","Category","Type","Month"):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
        self.tree.pack(fill=tk.BOTH, padx=20, pady=10)

    def _setup_delete_button(self):
        tk.Button(
            self.root,
            text="Delete Selected Record",
            bg="#c0392b",
            fg="white",
            command=self.delete_selected
        ).pack(pady=5)

    # ---------- Core Logic ----------
    def add_transaction(self):
        if not self.amount.get().strip():
            messagebox.showwarning("Missing Amount", "Please add amount first")
            return
        try:
            t = Transaction(
                float(self.amount.get()),
                self.category.get(),
                self.type_var.get(),
                self.month_var.get()
            )
            self.db.insert_transaction(t)
            self.amount.delete(0, tk.END)
            self.refresh()
        except ValueError:
            messagebox.showerror("Invalid Input", "Amount must be a valid number")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def set_budget(self):
        if not self.budget_entry.get().strip():
            messagebox.showwarning("Missing Budget", "Please enter a budget amount")
            return
        try:
            limit = float(self.budget_entry.get())
            self.db.set_budget(self.summary_month.get(), limit)
            self.budget_entry.delete(0, tk.END)
            self.refresh()
        except ValueError:
            messagebox.showerror("Invalid Input", "Budget must be a valid number")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def refresh(self, show_message=False):
        month = self.summary_month.get()
        rows = self.db.fetch_transactions_by_month(month)

        for item in self.tree.get_children():
            self.tree.delete(item)

        if not rows:
            self.summary_label.config(text=f"Month: {month} | No transactions found")
            if show_message:
                messagebox.showinfo("No Records", f"No income or expense records found for {month}.")
            return

        income = sum(r[1] for r in rows if r[3] == "Income")
        expense = sum(r[1] for r in rows if r[3] == "Expense")
        savings = income - expense
        budget = self.db.get_budget(month)

        self.summary_label.config(
            text=f"Month: {month} | Income: {income} | Expense: {expense} | "
                 f"Savings: {savings} | Budget: {budget}"
        )

        for r in rows:
            self.tree.insert("", tk.END, values=(r[0], r[1], r[2], r[3], r[4]))

        if budget and expense > budget:
            messagebox.showwarning("Budget Alert", "Monthly budget exceeded!")

    def delete_selected(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Select Record", "Please select a record to delete")
            return
        for item in selected:
            t_id = int(self.tree.item(item)['values'][0])
            self.db.delete_transaction_by_id(t_id)
        self.refresh()

    def show_chart(self):
        month = self.summary_month.get()
        rows = self.db.fetch_transactions_by_month(month)
        if not rows:
            messagebox.showinfo("No Records", f"No income or expense data available for {month}.")
            return

        income = sum(r[1] for r in rows if r[3] == "Income")
        expense = sum(r[1] for r in rows if r[3] == "Expense")
        if income == 0 and expense == 0:
            messagebox.showinfo("No Data", f"No income or expense amounts to display for {month}.")
            return

        plt.figure()
        plt.pie([income, expense], labels=["Income", "Expense"], autopct="%1.1f%%")
        plt.title(f"Financial Summary - {month}")
        plt.show()
