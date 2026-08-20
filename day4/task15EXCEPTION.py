def safe_division(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
        return None
    except TypeError:
        print("Error: Both arguments must be numbers.")
        return None

print("--- Task 1 ---")
print(safe_division(10, 2))
print(safe_division(10, 0))
print(safe_division(10, "a"))
print()
