\# Personal Expense Tracker \& Budget Advisor



\## CSE101 Capstone Mini-Project



\### Project Introduction



Personal Expense Tracker \& Budget Advisor is a Python-based

application designed to manage personal income and expenses.



It allows users to record transactions, manage category-wise

budgets, monitor spending and generate financial reports.



The application also uses Pandas, NumPy and Matplotlib

for financial data analysis and visualization.



\## Features



1\. Add Income

2\. Add Expense

3\. View All Transactions

4\. Search Transactions

5\. Sort Transactions

6\. Set Category Budgets

7\. View Budget Status

8\. Financial Summary

9\. Category Frequency Report

10\. Data Analysis and Charts



\## Technologies Used



\- Python 3.14

\- Object-Oriented Programming

\- CSV and JSON

\- Pandas

\- NumPy

\- Matplotlib

\- Seaborn



\## Project Structure



Personal\_Expense\_Tracker/

│

├── main.py

├── models.py

├── storage.py

├── analysis.py

├── utils.py

├── generate\_data.py

├── README.md

├── requirements.txt

│

├── data/

│   ├── transactions.csv

│   └── budgets.json

│

├── charts/

├── reports/

├── documentation/

└── screenshots/



\## Installation Instructions



\### Step 1: Install Python



Install Python and verify it using:



python --version



\### Step 2: Install Required Libraries



python -m pip install -r requirements.txt



\### Step 3: Generate Sample Data



python generate\_data.py



The script generates 120 sample transactions.

It avoids adding the same demo transaction IDs again.



\### Step 4: Run the Application



python main.py



\## Data Storage



The application uses:



\- CSV to store income and expense transactions.

\- JSON to store category-wise budgets.



\## Data Analysis



Pandas is used to load, clean, filter and group transaction data.



NumPy is used for statistical calculations such as:



\- Mean

\- Median

\- Standard Deviation

\- Total and Maximum



Three charts are generated:



1\. Category-wise Expense Bar Chart

2\. Monthly Income vs Expense Line Chart

3\. Transaction Amount Histogram



The analysis summary is saved in:



reports/insights.txt



\## Unit-wise Concept Mapping



\### Unit 1: Python Fundamentals



\- While loop

\- If-elif-else

\- Break and Continue

\- Input validation

\- Type casting

\- F-strings

\- Flowchart



\### Unit 2: Functions and Data Structures



\- Functions

\- Lists

\- Tuples

\- Sets

\- Dictionaries

\- Recursion

\- List Comprehension

\- Frequency Counting

\- Sorting



\### Unit 3: Object-Oriented Programming



\- Classes and Objects

\- Constructors

\- Encapsulation

\- Inheritance

\- Polymorphism

\- CSV and JSON

\- Custom Exception

\- Lambda



\### Unit 4: Data Processing



\- Pandas

\- NumPy

\- Matplotlib

\- Seaborn

\- Data Cleaning

\- Data Grouping

\- Data Visualization



\## Conclusion



The project demonstrates the practical application

of Python programming concepts through a personal

finance management system.



It combines basic programming, object-oriented

programming, file handling and data analysis

in one integrated application.

