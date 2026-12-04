# Demo 4: Mini MoMo, a tiny mobile money app with a scam check.
# This is what you'll build yourself by the end of the week.

import os

balance = 10000.00
statement = "statement.txt"

# Remember everyone we've paid before, from the statement file
paid_before = []
if os.path.exists(statement):
    with open(statement) as f:
        for line in f:
            paid_before.append(line.split(",")[0])

print("Welcome to Mini MoMo")

while True:
    print()
    print("1. Check balance")
    print("2. Send money")
    print("3. Exit")
    choice = input("Choose 1, 2 or 3: ")

    if choice == "1":
        print(f"Your balance is GHS {balance:,.2f}")

    elif choice == "2":
        name = input("Send to: ")
        try:
            amount = float(input("Amount (GHS): "))
        except ValueError:
            print("Please type a number, like 250 or 99.50")
            continue

        if amount > balance:
            print("Sorry, you don't have enough money.")
            continue

        # Scam check
        warnings = []
        if amount >= 5000:
            warnings.append("This is a large payment.")
        if name not in paid_before and amount >= 1000:
            warnings.append(f"You have never sent money to {name} before.")

        if warnings:
            print()
            print("!!! SCAM CHECK !!!")
            for warning in warnings:
                print(" -", warning)
            print("Scammers often ask for large payments to new people.")
            answer = input("Are you sure you want to continue? (yes/no): ")
            if answer.lower() != "yes":
                print("Payment cancelled. Well done for checking!")
                continue

        balance = balance - amount
        paid_before.append(name)
        with open(statement, "a") as f:
            f.write(f"{name},{amount}\n")
        print(f"Sent GHS {amount:,.2f} to {name}. New balance: GHS {balance:,.2f}")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Please choose 1, 2 or 3.")
