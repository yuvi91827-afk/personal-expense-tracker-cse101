
import math


# Custom Exception
class InvalidAmountError(Exception):
    """Raised when an invalid transaction or budget amount is entered."""
    pass


# Helper function for amount validation
def validate_amount(value, field_name="Amount"):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise InvalidAmountError(f"{field_name} must be a number.")

    if not math.isfinite(value) or value <= 0:
        raise InvalidAmountError(f"{field_name} must be greater than zero.")

    return float(value)


# Parent Class
class Transaction:

    def __init__(self, transaction_id, amount, category, date, description=""):
        self.transaction_id = str(transaction_id).strip()

        if not self.transaction_id:
            raise ValueError("Transaction ID cannot be empty.")

        self.amount = amount
        self.category = str(category).strip()
        self.date = str(date).strip()
        self.description = str(description).strip()

        if not self.category:
            raise ValueError("Category cannot be empty.")

        if not self.date:
            raise ValueError("Date cannot be empty.")

    # Encapsulation using a private attribute
    @property
    def amount(self):
        return self.__amount

    @amount.setter
    def amount(self, value):
        self.__amount = validate_amount(value, "Transaction amount")

    # Parent method
    def get_details(self):
        return f"Transaction: ₹{self.amount:.2f}"

    # Convert object into a dictionary for CSV storage
    def to_record(self):
        return {
            "transaction_id": self.transaction_id,
            "type": self.transaction_type,
            "amount": self.amount,
            "category": self.category,
            "date": self.date,
            "description": self.description
        }


# Child Class 1
class Expense(Transaction):

    transaction_type = "Expense"

    # Method overriding (Polymorphism)
    def get_details(self):
        return (
            f"[EXPENSE] ₹{self.amount:,.2f} | "
            f"{self.category} | {self.date} | "
            f"{self.description}"
        )


# Child Class 2
class Income(Transaction):

    transaction_type = "Income"

    # Method overriding (Polymorphism)
    def get_details(self):
        return (
            f"[INCOME] ₹{self.amount:,.2f} | "
            f"{self.category} | {self.date} | "
            f"{self.description}"
        )


# Budget Management Class
class Budget:

    def __init__(self, category, limit):
        self.category = str(category).strip()

        if not self.category:
            raise ValueError("Budget category cannot be empty.")

        self.limit = limit

    # Encapsulated budget limit
    @property
    def limit(self):
        return self.__limit

    @limit.setter
    def limit(self, value):
        self.__limit = validate_amount(value, "Budget limit")

    # Calculate remaining budget
    def get_remaining(self, amount_spent):
        if (
            isinstance(amount_spent, bool)
            or not isinstance(amount_spent, (int, float))
            or not math.isfinite(amount_spent)
            or amount_spent < 0
        ):
            raise InvalidAmountError(
                "Amount spent must be a valid non-negative number."
            )

        return round(self.limit - amount_spent, 2)

    # Check budget status
    def get_status(self, amount_spent):
        remaining = self.get_remaining(amount_spent)

        if remaining < 0:
            return f"Over budget by ₹{abs(remaining):,.2f}"

        elif remaining == 0:
            return "Budget fully used!"

        else:
            return f"Within budget. Remaining: ₹{remaining:,.2f}"

