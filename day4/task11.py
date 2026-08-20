def make_counter():
    count = 0
    def counter():
        nonlocal count
        count += 1
        return count
    return counter

print("--- Task 3 ---")
counter_a = make_counter()
counter_b = make_counter()

# Call counter_a 3 times, counter_b 5 times
for _ in range(3):
    result_a = counter_a()
for _ in range(5):
    result_b = counter_b()

print(f"counter_a called 3 times -> final value: {result_a}")
print(f"counter_b called 5 times -> final value: {result_b}")
print("This proves the two counters are independent (3 != 5, no shared state).\n")
