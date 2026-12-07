
import math

from models import InvalidAmountError


# Fixed category collections (Tuple)
EXPENSE_CATEGORIES = (
    "Food",
    "Travel",
    "Shopping",
    "Education",
    "Entertainment",
    "Health",
    "Bills",
    "Other"
)

INCOME_CATEGORIES = (
    "Salary",
    "Freelance",
    "Business",
    "Investment",
    "Gift",
    "Other"
)


# Input validation and type casting
def get_valid_amount(prompt):

    while True:
        try:
            amount = float(input(prompt))

            if not math.isfinite(amount) or amount <= 0:
                raise InvalidAmountError(
                    "Amount must be greater than zero."
                )

            return amount

        except ValueError:
            print("Invalid input! Please enter a numeric amount.")
            continue

        except InvalidAmountError as error:
            print(error)
            continue


# Validate menu choices
def get_valid_choice(prompt, minimum, maximum):

    while True:
        try:
            choice = int(input(prompt))

            if minimum <= choice <= maximum:
                return choice

            print(
                f"Please enter a choice between "
                f"{minimum} and {maximum}."
            )

        except ValueError:
            print("Invalid choice! Please enter a whole number.")
            continue


# Get unique categories (Set)
def get_unique_categories(transactions):

    return {
        transaction.category
        for transaction in transactions
    }


# Filter transactions using List Comprehension
def filter_transactions(
    transactions,
    category=None,
    transaction_type=None
):

    return [
        transaction
        for transaction in transactions

        if (category is None or
            transaction.category.lower() == category.lower())

        and (transaction_type is None or
             transaction.transaction_type.lower() ==
             transaction_type.lower())
    ]


# Frequency counting using Dictionary
def frequency_count(transactions, transaction_type=None):

    frequency = {}

    for transaction in transactions:

        if (
            transaction_type is not None
            and transaction.transaction_type.lower()
            != transaction_type.lower()
        ):
            continue

        category = transaction.category

        frequency[category] = frequency.get(category, 0) + 1

    return frequency


# Sorting using Lambda
def sort_transactions(transactions, sort_by="date", descending=False):

    allowed_fields = (
        "amount",
        "date",
        "category",
        "transaction_id"
    )

    if sort_by not in allowed_fields:
        raise ValueError("Invalid sorting field.")

    if sort_by == "amount":
        return sorted(
            transactions,
            key=lambda transaction: transaction.amount,
            reverse=descending
        )

    return sorted(
        transactions,
        key=lambda transaction: str(
            getattr(transaction, sort_by)
        ).lower(),
        reverse=descending
    )


# Recursive function for nested transaction totals
def recursive_sum(values):

    # Base case
    if len(values) == 0:
        return 0.0

    first = values[0]

    # Handle nested lists and tuples
    if isinstance(first, (list, tuple)):
        first_total = recursive_sum(first)

    elif (
        isinstance(first, (int, float))
        and not isinstance(first, bool)
        and math.isfinite(first)
    ):
        first_total = float(first)

    else:
        raise TypeError("Only finite numbers are allowed.")

    # Recursive case
    return first_total + recursive_sum(values[1:])


# Format currency
def format_currency(amount):

    return f"₹{amount:,.2f}"
