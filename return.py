name = input("Enter customer name: ")
product = input("Enter product name: ")
days = int(input("Enter days since delivery: "))

if days <= 7 and days >= 0:
    status = "Eligible for return"
else:
    status = "Not eligible for return"

print("\n--- Return Details ---")
print("Customer Name:", name)
print("Product Name:", product)
print("Days since delivery:", days)
print("Status:", status)