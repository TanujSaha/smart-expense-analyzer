import pandas as pd
import matplotlib.pyplot as plt
import os

file_name = "expenses.csv"

# Create file if not exists
if not os.path.exists(file_name):
    df = pd.DataFrame(columns=["Amount", "Category"])
    df.to_csv(file_name, index=False)


def add_expense():
    amount = float(input("Enter expense amount: "))
    category = input("Enter category (Food/Travel/Shopping/Other): ")

    new_data = pd.DataFrame({
        "Amount": [amount],
        "Category": [category]
    })

    new_data.to_csv(file_name, mode='a', header=False, index=False)

    print("Expense added successfully!")


def view_expenses():
    df = pd.read_csv(file_name)

    if df.empty:
        print("No expenses recorded.")
    else:
        print("\nAll Expenses:\n")
        print(df)


def total_expense():
    df = pd.read_csv(file_name)

    total = df["Amount"].sum()

    print("\nTotal Spending:", total)


def category_summary():
    df = pd.read_csv(file_name)

    summary = df.groupby("Category")["Amount"].sum()

    print("\nCategory Wise Spending:\n")
    print(summary)


def visualize_expenses():
    df = pd.read_csv(file_name)

    summary = df.groupby("Category")["Amount"].sum()

    summary.plot(kind='pie', autopct='%1.1f%%')

    plt.title("Expense Distribution")
    plt.ylabel("")
    plt.show()


while True:

    print("\n===== Smart Expense Analyzer =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Category Summary")
    print("5. Visualize Expenses")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expense()

    elif choice == "4":
        category_summary()

    elif choice == "5":
        visualize_expenses()

    elif choice == "6":
        print("Exiting program...")
        break

    else:
        print("Invalid choice")