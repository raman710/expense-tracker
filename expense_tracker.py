import os

FILE_NAME = "expenses.txt"

# Create file if it doesn't exist
if not os.path.exists(FILE_NAME):
    open(FILE_NAME, "w").close()


# Add Expense
def add_expense():
    date = input("Enter Date (DD-MM-YYYY): ")
    category = input("Enter Category: ")
    amount = input("Enter Amount: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"{date},{category},{amount}\n")

    print("Expense Added Successfully!")


# View Expenses
def view_expenses():
    with open(FILE_NAME, "r") as file:
        data = file.readlines()

    if not data:
        print("No Expenses Found!")
        return

    print("\n---------- Expense Records ----------")
    print("Date\t\tCategory\tAmount")
    print("-" * 40)

    for line in data:
        expense = line.strip().split(",")
        print(f"{expense[0]}\t{expense[1]}\t\t₹{expense[2]}")


# Search Expense
def search_expense():
    keyword = input("Enter Date or Category: ").lower()

    found = False

    with open(FILE_NAME, "r") as file:
        for line in file:
            expense = line.strip().split(",")

            if keyword == expense[0].lower() or keyword == expense[1].lower():
                print("\nExpense Found")
                print("Date:", expense[0])
                print("Category:", expense[1])
                print("Amount: ₹", expense[2])
                found = True

    if not found:
        print("No Matching Record Found!")


# Calculate Total Expense
def total_expense():
    total = 0

    with open(FILE_NAME, "r") as file:
        for line in file:
            expense = line.strip().split(",")
            total += float(expense[2])

    print(f"\nTotal Expense = ₹{total}")


# Delete Expense
def delete_expense():
    date = input("Enter Date of Expense to Delete: ")

    with open(FILE_NAME, "r") as file:
        data = file.readlines()

    updated = []
    found = False

    for line in data:
        expense = line.strip().split(",")

        if expense[0] == date and not found:
            found = True
            continue

        updated.append(line)

    if found:
        with open(FILE_NAME, "w") as file:
            file.writelines(updated)

        print("Expense Deleted Successfully!")
    else:
        print("Record Not Found!")


# Main Menu
while True:

    print("\n========== Expense Tracker ==========")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search Expense")
    print("4. Total Expense")
    print("5. Delete Expense")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        search_expense()

    elif choice == "4":
        total_expense()

    elif choice == "5":
        delete_expense()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Try Again.")