
import csv
import json
from pathlib import Path

from models import (
    Transaction,
    Expense,
    Income,
    Budget,
    InvalidAmountError
)


# Define project data folder paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

TRANSACTIONS_FILE = DATA_DIR / "transactions.csv"
BUDGETS_FILE = DATA_DIR / "budgets.json"


# CSV column names
FIELDNAMES = [
    "transaction_id",
    "type",
    "amount",
    "category",
    "date",
    "description"
]


# Create data files if they do not exist
def initialize_storage():

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not TRANSACTIONS_FILE.exists():
        with open(
            TRANSACTIONS_FILE,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=FIELDNAMES
            )

            writer.writeheader()

    if not BUDGETS_FILE.exists():
        with open(BUDGETS_FILE, "w", encoding="utf-8") as file:
            json.dump({}, file, indent=4)


# Save one transaction into CSV
def save_transaction(transaction):

    if not isinstance(transaction, Transaction):
        raise TypeError("Expected an Expense or Income object.")

    initialize_storage()

    with open(
        TRANSACTIONS_FILE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:
            if row["transaction_id"] == transaction.transaction_id:
                raise ValueError("Transaction ID already exists.")

    with open(
        TRANSACTIONS_FILE,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=FIELDNAMES
        )

        writer.writerow(transaction.to_record())


# Load transactions from CSV
def load_transactions():

    initialize_storage()

    transactions = []

    with open(
        TRANSACTIONS_FILE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for row_number, row in enumerate(reader, start=2):

            try:
                transaction_type = row["type"].strip().lower()

                if transaction_type == "expense":
                    transaction_class = Expense

                elif transaction_type == "income":
                    transaction_class = Income

                else:
                    raise ValueError("Unknown transaction type.")

                transaction = transaction_class(
                    row["transaction_id"],
                    float(row["amount"]),
                    row["category"],
                    row["date"],
                    row.get("description", "")
                )

                transactions.append(transaction)

            except (
                KeyError,
                TypeError,
                ValueError,
                InvalidAmountError
            ) as error:

                raise ValueError(
                    f"Invalid CSV data at row {row_number}: {error}"
                ) from error

    return transactions


# Save category budgets into JSON
def save_budgets(budgets):

    initialize_storage()

    budget_data = {}

    for category, budget in budgets.items():

        if not isinstance(budget, Budget):
            raise TypeError(
                f"Expected a Budget object for {category}."
            )

        budget_data[budget.category] = budget.limit

    with open(BUDGETS_FILE, "w", encoding="utf-8") as file:

        json.dump(
            budget_data,
            file,
            indent=4
        )


# Load budgets from JSON
def load_budgets():

    initialize_storage()

    with open(BUDGETS_FILE, "r", encoding="utf-8") as file:

        budget_data = json.load(file)

    if not isinstance(budget_data, dict):
        raise ValueError("Budget JSON must contain an object.")

    budgets = {}

    for category, limit in budget_data.items():

        budgets[category] = Budget(
            category,
            limit
        )

    return budgets
