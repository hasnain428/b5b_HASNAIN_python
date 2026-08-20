def process_order(order):
    try:
        item = order["item"]
        price = order["price"]
    except KeyError as e:
        print(f"Error: missing required key {e} in order.")
    else:
        print(f"Order details -> Item: {item}, Price: {price}")
    finally:
        print("Processing complete")

print("--- Task 6 ---")
process_order({"item": "Laptop", "price": 999.99})
print()
process_order({"item": "Mouse"})