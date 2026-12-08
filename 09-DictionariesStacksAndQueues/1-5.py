store = {
    'Laptop': 15,
    'Desktop PC': 10,
    'Monitor': 25,
    'Keyboard': 50,
    'Mouse': 60,
    'External Hard Drive': 30,
    'Printer': 12,
    'Router': 20,
    'USB Flash Drive': 100,
    'Graphics Card': 8
}

total = 0
print("PRODUCT                 QUANTITY")
for product, quantity in store.items():
    print(f"{product:<24}{quantity}")
    total = total + quantity

print(f"\nTotal number of products in the store: {total}")