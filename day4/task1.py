def build_invoice(customer_name, *args, **kwargs):
    total = sum(args)
    print(f"Customer: {customer_name}")
    print(f"Total: {total}")
    for key, value in kwargs.items():
        print(f"{key}: {value}")

build_invoice("Alice", 10, 20, 30, discount=5, tax=3)