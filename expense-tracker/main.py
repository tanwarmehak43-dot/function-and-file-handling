file_name = "expenses.txt"

def add_expense():
    category = input("Category: ")
    amount = input("Amount: ")

    with open(file_name, "a") as file:
        file.write(category + "," + amount + "\n")

def view_expenses():
    total = 0
    with open(file_name, "r") as file:
        for line in file:
            category, amount = line.strip().split(",")
            print(category, "-", amount)
            total += int(amount)

    print("Total Expense:", total)

while True:
    print("\n1.Add Expense 2.View Expenses 3.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        break