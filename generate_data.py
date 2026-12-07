
import random
from datetime import date, datetime, timedelta

from models import Expense, Income
from storage import initialize_storage, load_transactions, save_transaction


def generate_sample_data():

    random_generator = random.Random(42)

    initialize_storage()

    # Check existing transaction IDs
    existing_transactions = load_transactions()

    existing_ids = {
        transaction.transaction_id
        for transaction in existing_transactions
    }

    expense_categories = [
        "Food",
        "Travel",
        "Shopping",
        "Education",
        "Entertainment",
        "Health",
        "Bills",
        "Other"
    ]

    income_categories = [
        "Salary",
        "Freelance",
        "Business",
        "Investment",
        "Gift"
    ]

    expense_descriptions = [
        "Food and groceries",
        "Local transport",
        "Online shopping",
        "Study materials",
        "Movie and entertainment",
        "Medical expenses",
        "Monthly bills",
        "Personal expenses"
    ]

    income_descriptions = [
        "Monthly salary",
        "Freelance project payment",
        "Business earnings",
        "Investment returns",
        "Gift received"
    ]

    # Generate dates from January 1 to today
    today = date.today()
    start_date = date(today.year, 1, 1)

    total_days = (today - start_date).days

    added_count = 0
    skipped_count = 0

    # Generate 120 records:
    # First 30 income, remaining 90 expenses
    for number in range(1, 121):

        transaction_id = f"DEMO{number:04d}"

        # Avoid duplicate records if script is run again
        if transaction_id in existing_ids:
            skipped_count += 1
            continue

        random_days = random_generator.randint(0, total_days)

        transaction_date = (
            start_date + timedelta(days=random_days)
        ).isoformat()

        if number <= 30:

            category = random_generator.choice(
                income_categories
            )

            amount = random_generator.randint(15000, 50000)

            description = random_generator.choice(
                income_descriptions
            )

            transaction = Income(
                transaction_id,
                amount,
                category,
                transaction_date,
                description
            )

        else:

            category = random_generator.choice(
                expense_categories
            )

            amount = random_generator.randint(100, 7000)

            description = random_generator.choice(
                expense_descriptions
            )

            transaction = Expense(
                transaction_id,
                amount,
                category,
                transaction_date,
                description
            )

        save_transaction(transaction)

        existing_ids.add(transaction_id)
        added_count += 1

    all_transactions = load_transactions()

    print("\n===================================")
    print("     SAMPLE DATA GENERATION")
    print("===================================")

    print(f"New records added: {added_count}")
    print(f"Existing records skipped: {skipped_count}")
    print(f"Total records available: {len(all_transactions)}")

    print("\nSample data generation completed!")


if __name__ == "__main__":
    generate_sample_data()
