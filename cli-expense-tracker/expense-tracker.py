import datetime
import json
import os

FILE = "expenses.json"

if not os.path.exists(FILE):
    with open(FILE, "w") as f:
        json.dump([], f)

with open(FILE, "r") as f:
    try:
        expenses = json.load(f)
    except json.JSONDecodeError:
        expenses = []

def delete_expense(desc):
    global expenses
    update_data = [e for e in expenses if e["description"].lower() != desc.lower()]

    if len(update_data) == len(expenses):
        print(f"No expense found with description '{desc}'")    

    else:
        expenses = update_data
        with open(FILE, "w") as f:
            json.dump(update_data, f, indent=4)

    print(f"Expense with description '{desc}' deleted successfully!")

while True:
    print("\n1. Add Expense: ")
    print("2. View All Expense: ")
    print("3. View Total Expense: ")
    print("4. Delete Expense: ")
    print("5. Exit: ")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        amount = input("Enter Amount: ")
        category = input("Enter Category: ")
        description = input("Enter Description: ")

        print("\n Date:")
        print("1. Enter Date (dd-mm-yyyy)")
        print("2. Use Today's Date Automatically")

        date_choice = input("Select option (1/2): ")
        if date_choice == "1":
           date = input("Enter Date (dd-mm-yyyy)")
        elif date_choice == "2":
            date = datetime.date.today().strftime("%d-%m-%Y")
        else:
            print("Invalid choice, using today's date by default.")
            date = datetime.date.today().strftime("%d-%m-%Y")

        expenses.append({"amount": amount, 
                         "category": category,
                         "description": description,
                         "date": date
                         })
        
        with open(FILE, "w") as f:
            json.dump(expenses, f, indent=4)
        
        print("\n Expense Added Successfully..!")

    elif choice == "2":
        if not expenses:
            print("Not Expenses yet!")
        else:
            print("\n ----All Expenses----")
            for e in expenses:
                print(f"{e['amount']} - {e['category']} - {e['description']} - {e['date']}")

    elif choice == "3":
        total = sum(int(e['amount']) for e in expenses)
        print(f"\nTotal Expenses: {total}")

    elif choice == "4":
        desc = input("Enter description of expense to delete: ")
        delete_expense(desc)

    elif choice == "5":
        break

    else:
        print("Invalid Choice!")