def make_validator(min_value):
    def validate(number):
        return number >= min_value
    return validate

print("--- Task 6 ---")
validate_min_10 = make_validator(10)
validate_min_100 = make_validator(100)

test_numbers = [5, 10, 50, 100, 150]

for n in test_numbers:
    print(f"validate_min_10({n}) -> {validate_min_10(n)}")

print()
for n in test_numbers:
    print(f"validate_min_100({n}) -> {validate_min_100(n)}")