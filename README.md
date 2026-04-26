# 💰 Personal Finance Management System

A Python-based desktop application that helps users manage their personal finances by tracking income, expenses, monthly budgets, and financial summaries. The system follows a clean layered architecture with proper validation, exception handling, and testability in mind.

---

## 📌 Features

- Add income and expense transactions
- Categorize transactions (Food, Travel, Utilities, etc.)
- Set and monitor monthly budgets
- View monthly financial summaries (Income, Expense, Savings)
- Visualize data using pie charts
- Delete transactions safely
- Persistent data storage using SQL database
- Unit testing with a mock database (no real DB dependency)

---

## 🏗️ Project Architecture

The project follows a **layered architecture** to ensure separation of concerns:

- **GUI Layer**: Handles user interaction (Tkinter)
- **Logic Layer**: Business rules and validation
- **Database Layer**: Data persistence and retrieval
- **Testing Layer**: Unit tests using a mock database

### Data Flow
User inputs → GUI → Logic validation → Database operations → GUI refresh → Messages / Charts

---
## 📁 Project Structure

```
Personal-Finance-Manager/
│
├── main.py # Application entry point
├── gui.py # GUI management using Tkinter
├── logic.py # Business logic (Transaction, Budget)
├── db.py # Database handling (CRUD operations)
├── tests # Unit tests for logic layer
└── README.md
```

---


## 🛠️ Technologies Used

- **Python 3**
- **Tkinter** – GUI development
- **SQL Server (Express Edition)** – Persistent data storage
- **pyodbc** – Database connectivity
- **Matplotlib** – Data visualization (charts)
- **unittest** – Unit testing framework
- **unittest.mock (MagicMock)** – Mock database for isolated tests

---

## ⚙️ Installation & Run Steps

1. **Clone the repository**

   ```bash
    git clone https://github.com/RabiyaMalik242/Personal-Finance-Management-System.git
    cd Personal-Finance-Manager
   ```

2. **Create and activate virtual environment (optional but recommended)**

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. **Install required packages**

   ```bash
    pip install pyodbc matplotlib
   ```

   
4. **Set up SQL Server Database**

   * Install SQL Server Express

   * Install ODBC Driver 18 for SQL Server

   * Create a database named:

   ```bash
   CREATE DATABASE FinanceDB;
   ```

   Tables are created automatically when the application runs for the first time.

5. **Update database connection (if needed)**

   In `database.py`, update the connection string if your SQL Server instance name is different:

   ```bash
   SERVER=YOUR_SERVER_NAME\SQLEXPRESS
   ```

6. **Run the application**

   ```bash
   python main.py
   ```

7. **Run unit tests**

   ```bash
   python unit_test.py
   ```

   Unit tests use a mock database, so no real database connection is required.

### 📌 Notes

* Ensure SQL Server is running before launching the application.

* The GUI automatically refreshes data after each operation.

* Budget warnings are shown when monthly expenses exceed the set limit.


---

## 🧠 Core Classes Overview

### `Transaction` (logic.py)
- Validates transaction amount and type
- Stores amount, category, type, and month

### `Budget` (logic.py)
- Stores monthly budget limit
- Checks if expenses exceed the budget

### `DatabaseHandler` (db.py)
- Creates database tables
- Inserts, fetches, deletes transactions
- Stores and retrieves monthly budgets
- Handles database-related exceptions

### `GUIManager` (gui.py)
- Builds and manages the UI
- Connects GUI actions to logic and database layers
- Displays summaries, warnings, and charts

---

## ⚠️ Error Handling Strategy

The application includes robust error handling for:

- Invalid user input (non-numeric or negative values)
- Missing required fields
- Budget violations
- Database connection or query failures
- Empty data scenarios (no records found)

Errors are handled using:
- `try-except` blocks
- Custom validation logic
- User-friendly popup messages

---

## 🧪 Testing Strategy

- Unit tests are written for the logic layer
- Database operations are tested using a **mock database**
- Tests do not depend on an actual SQL server
- Ensures reliability, isolation, and repeatability

### Tools Used
- `unittest`
- Mock database classes

---

## 🔁 Refactoring Highlights

### Before
- Logic mixed with GUI
- Direct dependency on SQL database in tests

### After
- Clear separation of GUI, logic, and database
- Mock database introduced for testing
- Improved readability and maintainability

**Benefits:**
- Easier testing
- Cleaner codebase
- Better scalability
- Reduced coupling

---

## 🔮 Future Improvements

- User authentication
- Export reports to PDF/CSV
- Advanced charts and analytics
- Cloud database support
- Mobile or web-based version

---

## 🏁 Conclusion

The **Personal Finance Management System** provides a user-friendly platform for tracking income and expenses, setting budgets, and visualizing financial summaries. It demonstrates modular design, robust error handling, and comprehensive testing strategies. This project serves as a foundation for further enhancements such as multi-user support, advanced analytics, and mobile integration, making personal finance management easier and more insightful for users.
