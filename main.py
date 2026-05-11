import json
from colorama import Fore
import time
import os
from datetime import datetime
import csv
import matplotlib.pyplot as plt

try:
    with open("expenses.json","r") as file:
        expenses = json.load(file)
except FileNotFoundError:
    expenses = []

def clear_screen():
        os.system("cls")  

def view_expenses():

    print("view expense selected")

    if len(expenses) == 0:
        print(Fore.RED + "no expense added yet")

    else:
        print("-----expenses------")

        for expense in expenses:

            print("-" * 40)
            print(f"📌 Name      : {expense['name']}")
            print(f"📂 Category  : {expense['category']}")
            print(f"💰 Amount    : ₹{expense['amount']}")
            print(f"📅 Date      : {expense['date']}")

    input("\nPress Enter to continue...")    

def add_expense():

    print("add expense selected")

    name = input("enter expense name : ")
    category = input("enter category : ")
    while True:
        try:
            amount = float(input("enter the expense amount in rupees : "))
            break
        except ValueError:
            print(Fore.RED + "❌ please enter numbers only!")

    date = datetime.now().strftime("%d-%m-%Y %H:%M")

    expense = {
        "name": name,
        "amount": amount,
        "category": category,
        "date": date
    }

    expenses.append(expense)

    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)

    print(Fore.GREEN + "\n✅ Expense added successfully!")

    input("\nPress Enter to continue...")

def show_total():

    print("show total selected")

    total = 0

    for expense in expenses:
        total = total + expense["amount"]

    if len(expenses) > 0:

        highest = max(expense["amount"] for expense in expenses)

        lowest = min(expense["amount"] for expense in expenses)

    else:
        highest = 0
        lowest = 0

    print("\n" + "-" * 40)

    print(Fore.YELLOW + f"💰 Total Expenses : ₹{total}")
    print(Fore.CYAN + f"📈 Highest Expense : ₹{highest}")
    print(Fore.GREEN + f"📉 Lowest Expense : ₹{lowest}")
    print(Fore.MAGENTA + f"🧾 Total Entries : {len(expenses)}")

    print("-" * 40)

    input("\nPress Enter to continue...")

def delete_expense():

    print("delete expense selected")

    delete_name = input("enter expense name to delete : ")

    found = False

    for expense in expenses:

        if expense["name"].lower() == delete_name.lower():

            expenses.remove(expense)

            with open("expenses.json", "w") as file:
                json.dump(expenses, file, indent=4)

            print(Fore.GREEN + "✅ expense deleted successfully")

            found = True

            break

    if found == False:
        print(Fore.RED + "❌ expense not found")

    input("\nPress Enter to continue...")

def search_expense():

    print("search expense selected")

    search_name = input("enter expense name to search : ")

    found = False

    for expense in expenses:

        if expense["name"].lower() == search_name.lower():

            print("\n" + "-" * 40)

            print(f"📌 Name      : {expense['name']}")
            print(f"📂 Category  : {expense['category']}")
            print(f"💰 Amount    : ₹{expense['amount']}")
            print(f"📅 Date      : {expense['date']}")

            print("-" * 40)

            found = True

    if found == False:
        print(Fore.RED + "❌ expense not found")

    input("\nPress Enter to continue...")

def search_by_category():

    print("search by category selected")

    search_category = input("enter category to search : ")

    found = False

    print("\n" + "-" * 40)

    for expense in expenses:

        if expense["category"].lower() == search_category.lower():

            print(f"📌 Name      : {expense['name']}")
            print(f"📂 Category  : {expense['category']}")
            print(f"💰 Amount    : ₹{expense['amount']}")
            print(f"📅 Date      : {expense['date']}")

            print("-" * 40)

            found = True

    if found == False:
        print(Fore.RED + "❌ no expenses found in this category")

    input("\nPress Enter to continue...")

def expense_statistics():

    if len(expenses) == 0:
        print(Fore.RED + "❌ no expenses available")

    else:

        total = 0

        highest = expenses[0]["amount"]
        lowest = expenses[0]["amount"]

        for expense in expenses:

            amount = expense["amount"]

            total += amount

            if amount > highest:
                highest = amount

            if amount < lowest:
                lowest = amount

        print("\n" + "=" * 40)

        print(Fore.YELLOW + "📊 EXPENSE STATISTICS")

        print("=" * 40)

        print(f"💰 Total Expenses  : ₹{total}")
        print(f"📈 Highest Expense : ₹{highest}")
        print(f"📉 Lowest Expense  : ₹{lowest}")
        print(f"🧾 Total Entries   : {len(expenses)}")

        print("=" * 40)

    input("\nPress Enter to continue...")

def reset_expenses():

    confirm = input(Fore.RED + "⚠️ Are you sure you want to delete ALL expenses? (yes/no): ")

    if confirm.lower() == "yes":

        expenses.clear()

        with open("expenses.json", "w") as file:
            json.dump(expenses, file, indent=4)

        print(Fore.GREEN + "\n✅ all expenses reset successfully!")

    else:
        print(Fore.YELLOW + "\nreset cancelled")

    input("\nPress Enter to continue...")

def export_to_csv():

    with open("expenses.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(["Name", "Category", "Amount", "Date"])

        for expense in expenses:

            writer.writerow([
                expense["name"],
                expense["category"],
                expense["amount"],
                expense["date"]
            ])

    print(Fore.GREEN + "\n✅ expenses exported to expenses.csv successfully!")

    input("\nPress Enter to continue...")

def category_analytics():

    if len(expenses) == 0:

        print(Fore.RED + "❌ no expenses available")

    else:

        category_totals = {}

        for expense in expenses:

            category = expense["category"]
            amount = expense["amount"]

            if category in category_totals:

                category_totals[category] += amount

            else:

                category_totals[category] = amount

        print("\n" + "=" * 40)

        print(Fore.CYAN + "📊 CATEGORY-WISE ANALYTICS")

        print("=" * 40)

        for category, total in category_totals.items():

            print(f"{category} → ₹{total}")

        print("=" * 40)

    input("\nPress Enter to continue...")

def show_chart():

    if len(expenses) == 0:

        print(Fore.RED + "❌ no expenses available")

        input("\nPress Enter to continue...")

    else:

        category_totals = {}

        for expense in expenses:

            category = expense["category"]
            amount = expense["amount"]

            if category in category_totals:

                category_totals[category] += amount

            else:

                category_totals[category] = amount

        categories = list(category_totals.keys())

        amounts = list(category_totals.values())

        plt.pie(amounts, labels=categories, autopct='%1.1f%%')

        plt.title("Expense Distribution By Category")

        plt.show()

def monthly_report():

    month = input("Enter month (MM): ")
    year = input("Enter year (YYYY): ")

    found = False

    total = 0

    print("\n" + "=" * 40)

    print(Fore.CYAN + f"📅 MONTHLY REPORT : {month}-{year}")

    print("=" * 40)

    for expense in expenses:

        expense_date = expense["date"]

        if month in expense_date and year in expense_date:

            print(f"📌 {expense['name']} | {expense['category']} | ₹{expense['amount']}")

            total += expense["amount"]

            found = True

    if found:

        print("\n" + "-" * 40)

        print(Fore.YELLOW + f"💰 Total Monthly Expense : ₹{total}")

    else:

        print(Fore.RED + "❌ no expenses found for this month")

    print("=" * 40)

    input("\nPress Enter to continue...")

while True:
    clear_screen()
    print("\n" + "=" * 40)
    print(Fore.CYAN + "💰 EXPENSE TRACKER")
    print("=" * 40)
    print(Fore.LIGHTBLUE_EX + "1 . Add Expense")
    print(Fore.LIGHTBLUE_EX +"2 . View Expense")
    print(Fore.LIGHTBLUE_EX +"3 . Show Total")
    print (Fore.LIGHTBLUE_EX +"4 . Delete Expense")
    print(Fore.LIGHTBLUE_EX+"5 . Search Expense")
    print(Fore.LIGHTBLUE_EX +"6 . Search By Category")
    print(Fore.LIGHTBLUE_EX + "7 . Expense Statistics")
    print(Fore.LIGHTBLUE_EX + "8 . Reset Expenses")
    print(Fore.LIGHTBLUE_EX + "9 . Export to CSV")
    print(Fore.LIGHTBLUE_EX +"10 . Category Analytics")
    print(Fore.LIGHTBLUE_EX +"11 . Show Expense Chart")
    print(Fore.LIGHTBLUE_EX +"12 . Monthly Report")
    print(Fore.LIGHTBLUE_EX +"13 . Exit Program")
    choice = input("enter your choce : ")

    if choice == "1":
        add_expense()


    elif choice =="2":
       view_expenses()

    elif choice == "3":
        show_total()

    elif choice == "4":
        delete_expense()

    elif choice == "5":
        search_expense()


    elif choice == "6":
        search_by_category()


    elif choice == "7":

       expense_statistics()


    elif choice == "8":

     reset_expenses()

    elif choice == "9":
     export_to_csv()  
    
    elif choice == "10":
     category_analytics()  

    elif choice == "11":
        show_chart()

    elif choice == "12":
        monthly_report()
     
      
    elif choice == "13":

     print("\n" + "=" * 40)

     print(Fore.CYAN + "💖 Thank you for using Expense Tracker!")

     print(Fore.YELLOW + "📁 Saving your data safely...")

     time.sleep(2)

     print(Fore.GREEN + "👋 Exiting program...")

     print("=" * 40)

     time.sleep(2)

     clear_screen()

     break

    else:
      print(Fore.RED + "\n❌ Invalid choice! Please select a valid option.")

    time.sleep(2)

