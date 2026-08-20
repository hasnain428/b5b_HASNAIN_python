def make_greeting(language):
    def greet(name):
        if language == "hindi":
            print(f"Namaste, {name}")
        else:
            print(f"Hello, {name}")
    return greet

print("--- Task 2 ---")
greet_hindi = make_greeting("hindi")
greet_english = make_greeting("english")
greet_hindi("Asha")
greet_english("John")
print()
