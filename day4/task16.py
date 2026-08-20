def get_item_safely(lst, index):
    try:
        return lst[index]
    except IndexError:
        print(f"Error: Index {index} is out of range.")
        return None

print("--- Task 2 ---")
numbers = [10, 20, 30]
print(get_item_safely(numbers, 1))
print(get_item_safely(numbers, 10))
print()
