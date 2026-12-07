
from datetime import datetime
from analysis import run_analysis

from models import (
    Expense,
    Income,
    Budget,
    InvalidAmountError
)

from storage import (
    initialize_storage,
    save_transaction,
    load_transactions,
    save_budgets,
    load_budgets
)

from utils import (
    EXPENSE_CATEGORIES,
    INCOME_CATEGORIES,
    get_valid_amount,
    get_valid_choice,
    filter_transactions,
    frequency_count,
    sort_transactions,
    recursive_sum,
    format_currency
)


# Generate unique transaction IDs
def generate_transaction_id(transactions, prefix):

    numbers = []

    for transaction in transactions:

        if transaction.transaction_id.startswith(prefix):

            suffix = transaction.transaction_id[len(prefix):]

            if suffix.isdigit():
                numbers.append(int(suffix))

    next_number = max(numbers, default=0) + 1

    return f"{prefix}{next_number:04d}"


# Select a category
def select_category(categories):

    for index, category in enumerate(categories, start=1):
        print(f"{index}. {category}")

    choice = get_valid_choice(
        "Select category: ",
        1,
        len(categories)
    )

    return categories[choice - 1]


# Get a valid transaction date
def get_transaction_date():

    today = datetime.now().strftime("%Y-%m-%d")

    while True:

        date_text = input(
            f"Enter date (YYYY-MM-DD) or press Enter for {today}: "
        ).strip()

        if not date_text:
            return today

        try:
            datetime.strptime(date_text, "%Y-%m-%d")
            return date_text

        except ValueError:
            print("Invalid date! Use YYYY-MM-DD format.")
            continue


# Add income or expense
def add_transaction(transactions, transaction_type):

    print(f"\n--- ADD {transaction_type.upper()} ---")

    if transaction_type == "Expense":
        categories = EXPENSE_CATEGORIES
        transaction_class = Expense
        prefix = "EXP"

    else:
        categories = INCOME_CATEGORIES
        transaction_class = Income
        prefix = "INC"

    print("\nAvailable Categories:")

    category = select_category(categories)

    amount = get_valid_amount("Enter amount (Rs.): ")

    date = get_transaction_date()

    description = input("Enter description: ").strip()

    transaction_id = generate_transaction_id(
        transactions,
        prefix
    )

    try:

        transaction = transaction_class(
            transaction_id,
            amount,
            category,
            date,
            description
        )

        save_transaction(transaction)

        transactions.append(transaction)

        print("\nTransaction added successfully!")
        print(transaction.get_details())
        print(f"Transaction ID: {transaction_id}")

    except (InvalidAmountError, ValueError, TypeError) as error:
        print(f"Error: {error}")


# Display all transactions
def view_transactions(transactions):

    print("\n========== ALL TRANSACTIONS ==========")

    if not transactions:
        print("No transactions available.")
        return

    print(
        f"{'ID':<12} {'TYPE':<10} {'CATEGORY':<16} "
        f"{'AMOUNT':>12} {'DATE':<12}"
    )

    print("-" * 68)

    for transaction in transactions:

        print(
            f"{transaction.transaction_id:<12} "
            f"{transaction.transaction_type:<10} "
            f"{transaction.category:<16} "
            f"{format_currency(transaction.amount):>12} "
            f"{transaction.date:<12}"
        )

    print(f"\nTotal Records: {len(transactions)}")


# Search transactions
def search_transactions_menu(transactions):

    keyword = input(
        "\nEnter ID, category, description or type to search: "
    ).strip().lower()

    if not keyword:
        print("Search keyword cannot be empty.")
        return

    results = [
        transaction
        for transaction in transactions

        if keyword in (
            transaction.transaction_id.lower()
            + " "
            + transaction.category.lower()
            + " "
            + transaction.description.lower()
            + " "
            + transaction.transaction_type.lower()
        )
    ]

    print("\n--- SEARCH RESULTS ---")

    if not results:
        print("No matching transactions found.")
        return

    for transaction in results:
        print(transaction.get_details())


# Sort transactions
def sort_transactions_menu(transactions):

    if not transactions:
        print("\nNo transactions to sort.")
        return

    print("\n1. Amount")
    print("2. Date")
    print("3. Category")
    print("4. Transaction ID")

    choice = get_valid_choice("Choose sorting field: ", 1, 4)

    fields = {
        1: "amount",
        2: "date",
        3: "category",
        4: "transaction_id"
    }

    print("\n1. Descending")
    print("2. Ascending")

    order = get_valid_choice("Choose order: ", 1, 2)

    sorted_data = sort_transactions(
        transactions,
        sort_by=fields[choice],
        descending=(order == 1)
    )

    print("\n--- SORTED TRANSACTIONS ---")

    for transaction in sorted_data:
        print(transaction.get_details())


# Set category budget
def set_category_budget(budgets):

    print("\n--- SET CATEGORY BUDGET ---")

    category = select_category(EXPENSE_CATEGORIES)

    amount = get_valid_amount("Enter budget limit (Rs.): ")

    budgets[category] = Budget(category, amount)

    save_budgets(budgets)

    print(
        f"\nBudget set successfully for {category}: "
        f"{format_currency(amount)}"
    )


# Display budget status
def view_budget_status(transactions, budgets):

    print("\n========== BUDGET STATUS ==========")

    if not budgets:
        print("No budgets have been configured.")
        return

    spending = {}

    for category in budgets:
        spending[category] = 0.0

    for transaction in transactions:

        if transaction.transaction_type == "Expense":

            if transaction.category in spending:
                spending[transaction.category] += transaction.amount

    for category, budget in budgets.items():

        spent = spending[category]

        print(f"\nCategory: {category}")
        print(f"Budget: {format_currency(budget.limit)}")
        print(f"Spent: {format_currency(spent)}")
        print(f"Status: {budget.get_status(spent)}")


# Display financial summary
def financial_summary(transactions):

    print("\n========== FINANCIAL SUMMARY ==========")

    income_amounts = [
        transaction.amount
        for transaction in transactions
        if transaction.transaction_type == "Income"
    ]

    expense_amounts = [
        transaction.amount
        for transaction in transactions
        if transaction.transaction_type == "Expense"
    ]

    total_income = recursive_sum(income_amounts)

    total_expenses = recursive_sum(expense_amounts)

    savings = total_income - total_expenses

    print(f"Total Income:   {format_currency(total_income)}")
    print(f"Total Expenses: {format_currency(total_expenses)}")
    print(f"Net Savings:    {format_currency(savings)}")

    if savings > 0:
        print("Financial Status: Positive savings!")

    elif savings < 0:
        print("Financial Status: Expenses exceed income.")

    else:
        print("Financial Status: Income and expenses are equal.")


# Display category frequency
def category_frequency_report(transactions):

    print("\n========== EXPENSE CATEGORY FREQUENCY ==========")

    frequency = frequency_count(
        transactions,
        transaction_type="Expense"
    )

    if not frequency:
        print("No expense records available.")
        return

    sorted_frequency = sorted(
        frequency.items(),
        key=lambda item: item[1],
        reverse=True
    )

    for category, count in sorted_frequency:
        print(f"{category}: {count} transaction(s)")


# Main application
def main():

    initialize_storage()

    transactions = load_transactions()

    budgets = load_budgets()

    print("\n========================================")
    print("   PERSONAL EXPENSE TRACKER")
    print("   PERSONAL FINANCE MANAGEMENT SYSTEM")
    print("========================================")

    while True:

        print("\n--------------- MAIN MENU ---------------")

        print("1. Add Income")
        print("2. Add Expense")
        print("3. View All Transactions")
        print("4. Search Transactions")
        print("5. Sort Transactions")
        print("6. Set Category Budget")
        print("7. View Budget Status")
        print("8. Financial Summary")
        print("9. Category Frequency Report")
        print("10. Data Analysis & Generate Charts")
        print("0. Exit")

        print("-----------------------------------------")

        choice = get_valid_choice(
            "Enter your choice: ",
            0,
            10
        )

        if choice == 0:

            print("\nThank you for using Personal Expense Tracker!")
            print("Your data has been saved successfully.")
            break

        elif choice == 1:

            add_transaction(transactions, "Income")

        elif choice == 2:

            add_transaction(transactions, "Expense")

        elif choice == 3:

            view_transactions(transactions)

        elif choice == 4:

            search_transactions_menu(transactions)

        elif choice == 5:

            sort_transactions_menu(transactions)

        elif choice == 6:

            set_category_budget(budgets)

        elif choice == 7:

            view_budget_status(transactions, budgets)

        elif choice == 8:

            financial_summary(transactions)

        elif choice == 9:

            category_frequency_report(transactions)

        elif choice == 10:

            run_analysis()

        else:

            print("Invalid choice!")
            continue


if __name__ == "__main__":
    main()
