name = input("Enter customer name: ")
pan = input("Enter PAN number: ")
balance = float(input("Enter initial balance: "))

print("1. Deposit")
print("2. Withdraw")
choice = int(input("Enter your choice: "))

if choice == 1:
    amount = float(input("Enter deposit amount: "))
    balance = balance + amount
    print("Deposit successful")
elif choice == 2:
    amount = float(input("Enter withdrawal amount: "))
    if amount <= balance:
        balance = balance - amount
        print("Withdrawal successful")
    else:
        print("Insufficient balance")
else:
    print("Invalid choice")

print("\nCustomer Name:", name)
print("PAN Number:", pan)
print("Updated Balance:", balance)
