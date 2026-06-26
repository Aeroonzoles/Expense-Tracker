def add_expense():
    name = input("Enter expense name: ")
    amount = float(input("Enter amount (₹): "))
    category = input("Enter category (Food/Transport/Shopping/Other): ")
    
    with open("expenses.txt", "a") as f:
        f.write(f"{name},{amount},{category}\n")
    
    print(f"✅ Expense added! ₹{amount} for {name}")

add_expense()