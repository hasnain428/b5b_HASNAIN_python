class InvalidAgeError(Exception):
    """Raised when an age value is outside the allowed range (0-120)."""
    pass

def register_user(age):
    if age < 0 or age > 120:
        raise InvalidAgeError(f"Invalid age: {age}. Age must be between 0 and 120.")
    print(f"User registered successfully with age {age}.")

print("--- Task 3 ---")
try:
    register_user(25)
    register_user(150)
except InvalidAgeError as e:
    print(f"Registration failed: {e}")
print()
