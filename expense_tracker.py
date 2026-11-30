# Personal Expense Tracker by Harsh

expenses = []

def add_expense():
    name = input("Kya kharcha kiya? : ")
    amount = float(input("Kitne ka? : "))
    expenses.append({"name": name, "amount": amount})
    print("Expense Add Ho Gaya!\n")

def view_expenses():
    if not expenses:
        print("Abhi koi expense nahi hai.\n")
        return
    print("\n--- Tumhare Expenses ---")
    total = 0
    for e in expenses:
        print(f"{e['name']} - Rs. {e['amount']}")
        total += e['amount']
    print(f"Total Kharcha: Rs. {total}\n")

while True:
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Exit")
    choice = input("Choose (1-3): ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        print("Bye! Tracker Band Ho Gaya.")
        break
    else:
        print("Galat Choice!\n")
