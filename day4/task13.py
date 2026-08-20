mode = "global mode"

def outer_function():
    mode = "enclosing (outer) mode"

    def inner_function():
        mode = "local (inner) mode"
        print(f"Inside inner_function -> mode = {mode}")

    print(f"Inside outer_function (before calling inner) -> mode = {mode}")
    inner_function()
    print(f"Inside outer_function (after calling inner) -> mode = {mode}")

print("--- Task 5 ---")
print(f"At global scope -> mode = {mode}")
outer_function()
print(f"Back at global scope -> mode = {mode}")
print("This demonstrates LEGB: each 'mode' is looked up in its own Local scope first,")
print("and inner_function's local 'mode' never affects outer_function's or the global one.\n")
