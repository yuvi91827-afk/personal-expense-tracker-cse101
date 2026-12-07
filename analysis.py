
from pathlib import Path

import numpy as np
import pandas as pd

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns


# Project paths
BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = BASE_DIR / "data" / "transactions.csv"

CHART_DIR = BASE_DIR / "charts"

REPORT_DIR = BASE_DIR / "reports"


# Load and clean CSV data using Pandas
def load_and_clean_data():

    if not DATA_FILE.exists():
        raise FileNotFoundError("Transaction CSV file not found.")

    df = pd.read_csv(DATA_FILE)

    required_columns = [
        "transaction_id",
        "type",
        "amount",
        "category",
        "date",
        "description"
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing CSV columns: {missing_columns}"
        )

    original_rows = len(df)

    # Clean whitespace and empty strings
    for column in [
        "transaction_id",
        "type",
        "category",
        "date",
        "description"
    ]:

        df[column] = (
            df[column]
            .astype("string")
            .str.strip()
            .replace("", pd.NA)
        )

    # Convert amount to numeric
    df["amount"] = pd.to_numeric(
        df["amount"],
        errors="coerce"
    )

    # Convert dates to datetime
    df["date"] = pd.to_datetime(
        df["date"],
        errors="coerce"
    )

    # Standardize transaction types
    df["type"] = df["type"].str.title()

    # Count missing values
    missing_cells = int(df.isna().sum().sum())

    # Fill optional descriptions
    missing_descriptions = int(
        df["description"].isna().sum()
    )

    df["description"] = df["description"].fillna(
        "No description provided"
    )

    # Remove rows with missing required values
    required_fields = [
        "transaction_id",
        "type",
        "amount",
        "category",
        "date"
    ]

    missing_required_rows = int(
        df[required_fields].isna().any(axis=1).sum()
    )

    df = df.dropna(subset=required_fields)

    # Keep only valid transaction types and positive amounts
    valid_rows = (
        df["type"].isin(["Income", "Expense"])
        & (df["amount"] > 0)
    )

    invalid_rows = int((~valid_rows).sum())

    df = df.loc[valid_rows].copy()

    # Remove duplicate transaction IDs
    rows_before_duplicates = len(df)

    df = df.drop_duplicates(
        subset=["transaction_id"],
        keep="first"
    )

    duplicates_removed = (
        rows_before_duplicates - len(df)
    )

    # Create month column for grouping
    df["month"] = (
        df["date"]
        .dt.to_period("M")
        .astype(str)
    )

    df = df.sort_values("date").reset_index(drop=True)

    cleaning_summary = {
        "original_rows": original_rows,
        "cleaned_rows": len(df),
        "missing_cells": missing_cells,
        "missing_descriptions_filled": missing_descriptions,
        "missing_required_rows_removed": missing_required_rows,
        "invalid_rows_removed": invalid_rows,
        "duplicates_removed": duplicates_removed
    }

    return df, cleaning_summary


# Generate three different charts
def generate_charts(df):

    CHART_DIR.mkdir(parents=True, exist_ok=True)

    sns.set_theme(style="whitegrid")

    expenses = df[df["type"] == "Expense"].copy()

    # Chart 1: Category-wise expense bar chart
    plt.figure(figsize=(10, 6))

    if not expenses.empty:

        category_totals = (
            expenses.groupby("category", as_index=False)["amount"]
            .sum()
            .sort_values("amount", ascending=False)
        )

        sns.barplot(
            data=category_totals,
            x="category",
            y="amount"
        )

        plt.xticks(rotation=30, ha="right")
        plt.ylabel("Total Expense (Rs.)")

    else:
        plt.text(0.5, 0.5, "No expense data available",
                 ha="center", va="center")
        plt.axis("off")

    plt.title("Category-wise Expense Analysis")
    plt.tight_layout()

    plt.savefig(
        CHART_DIR / "category_expenses.png",
        dpi=150
    )

    plt.close()

    # Chart 2: Monthly income vs expense line chart
    monthly = df.pivot_table(
        index="month",
        columns="type",
        values="amount",
        aggfunc="sum",
        fill_value=0
    )

    for transaction_type in ["Income", "Expense"]:

        if transaction_type not in monthly.columns:
            monthly[transaction_type] = 0

    monthly = monthly.sort_index()

    plt.figure(figsize=(11, 6))

    plt.plot(
        monthly.index,
        monthly["Income"],
        marker="o",
        label="Income"
    )

    plt.plot(
        monthly.index,
        monthly["Expense"],
        marker="o",
        label="Expense"
    )

    plt.title("Monthly Income vs Expenses")
    plt.xlabel("Month")
    plt.ylabel("Amount (Rs.)")
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()

    plt.savefig(
        CHART_DIR / "income_vs_expenses.png",
        dpi=150
    )

    plt.close()

    # Chart 3: Transaction amount histogram
    plt.figure(figsize=(10, 6))

    if not expenses.empty:

        sns.histplot(
            data=expenses,
            x="amount",
            bins=15,
            kde=True
        )

        plt.xlabel("Expense Amount (Rs.)")

    else:
        plt.text(0.5, 0.5, "No expense data available",
                 ha="center", va="center")
        plt.axis("off")

    plt.title("Distribution of Transaction Amounts")
    plt.tight_layout()

    plt.savefig(
        CHART_DIR / "transaction_histogram.png",
        dpi=150
    )

    plt.close()

    print("\nThree charts generated successfully!")


# Generate insights using NumPy and Pandas
def generate_insights_report(df, cleaning_summary):

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    income_data = df.loc[
        df["type"] == "Income",
        "amount"
    ].to_numpy(dtype=float)

    expense_data = df.loc[
        df["type"] == "Expense",
        "amount"
    ].to_numpy(dtype=float)

    # NumPy statistical calculations
    total_income = float(np.sum(income_data))
    total_expenses = float(np.sum(expense_data))

    savings = total_income - total_expenses

    average_expense = (
        float(np.mean(expense_data))
        if len(expense_data) else 0
    )

    median_expense = (
        float(np.median(expense_data))
        if len(expense_data) else 0
    )

    standard_deviation = (
        float(np.std(expense_data))
        if len(expense_data) else 0
    )

    highest_expense = (
        float(np.max(expense_data))
        if len(expense_data) else 0
    )

    # Pandas grouping
    category_totals = (
        df[df["type"] == "Expense"]
        .groupby("category")["amount"]
        .sum()
        .sort_values(ascending=False)
    )

    monthly_summary = df.pivot_table(
        index="month",
        columns="type",
        values="amount",
        aggfunc="sum",
        fill_value=0
    )

    if not category_totals.empty:
        top_category = category_totals.index[0]
    else:
        top_category = "No expense records"

    # Build text report
    report_lines = [

        "PERSONAL EXPENSE TRACKER",
        "DATA ANALYSIS AND INSIGHTS REPORT",

        "=" * 45,

        "",
        "1. DATA CLEANING SUMMARY",

        f"Original records: {cleaning_summary['original_rows']}",
        f"Cleaned records: {cleaning_summary['cleaned_rows']}",

        f"Missing cells found: {cleaning_summary['missing_cells']}",

        f"Descriptions filled: {cleaning_summary['missing_descriptions_filled']}",

        f"Rows removed due to missing required fields: "
        f"{cleaning_summary['missing_required_rows_removed']}",

        f"Invalid rows removed: {cleaning_summary['invalid_rows_removed']}",

        f"Duplicate records removed: {cleaning_summary['duplicates_removed']}",

        "",
        "2. FINANCIAL SUMMARY",

        f"Total Income: Rs. {total_income:,.2f}",

        f"Total Expenses: Rs. {total_expenses:,.2f}",

        f"Net Savings: Rs. {savings:,.2f}",

        "",
        "3. EXPENSE STATISTICS",

        f"Average Expense: Rs. {average_expense:,.2f}",

        f"Median Expense: Rs. {median_expense:,.2f}",

        f"Standard Deviation: Rs. {standard_deviation:,.2f}",

        f"Highest Expense: Rs. {highest_expense:,.2f}",

        f"Top Spending Category: {top_category}",

        "",
        "4. CATEGORY-WISE EXPENSES",

        category_totals.to_string(),

        "",
        "5. MONTHLY INCOME AND EXPENSE SUMMARY",

        monthly_summary.to_string(),

        "",
        "6. KEY INSIGHTS"
    ]

    if savings > 0:
        report_lines.append(
            "The recorded income is greater than expenses."
        )

    elif savings < 0:
        report_lines.append(
            "Expenses are greater than the recorded income."
        )

    else:
        report_lines.append(
            "Income and expenses are equal."
        )

    if top_category != "No expense records":
        report_lines.append(
            f"{top_category} is the highest spending category."
        )

    report_lines.extend([
        "",
        "End of Report"
    ])

    report_path = REPORT_DIR / "insights.txt"

    report_path.write_text(
        "\n".join(report_lines),
        encoding="utf-8"
    )

    print("\nInsights report saved successfully!")
    print(f"Report location: {report_path}")

    return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "savings": savings,
        "average_expense": average_expense,
        "top_category": top_category
    }


# Main analysis function
def run_analysis():

    print("\n===================================")
    print("     EXPENSE DATA ANALYSIS")
    print("===================================")

    # Load and clean
    df, cleaning_summary = load_and_clean_data()

    print("\nData loaded and cleaned successfully!")

    print(
        f"Valid records available: "
        f"{cleaning_summary['cleaned_rows']}"
    )

    # Generate charts
    generate_charts(df)

    # Generate insights
    insights = generate_insights_report(
        df,
        cleaning_summary
    )

    print("\n========== ANALYSIS SUMMARY ==========")

    print(
        f"Total Income: Rs. "
        f"{insights['total_income']:,.2f}"
    )

    print(
        f"Total Expenses: Rs. "
        f"{insights['total_expenses']:,.2f}"
    )

    print(
        f"Net Savings: Rs. "
        f"{insights['savings']:,.2f}"
    )

    print(
        f"Average Expense: Rs. "
        f"{insights['average_expense']:,.2f}"
    )

    print(
        f"Top Spending Category: "
        f"{insights['top_category']}"
    )

    print("\nDATA ANALYSIS COMPLETED SUCCESSFULLY!")
