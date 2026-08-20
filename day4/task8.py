from functools import wraps

def require_positive(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if any(a <= 0 for a in args):
            print("Error: all arguments must be positive numbers")
            return None
        return func(*args, **kwargs)
    return wrapper

@require_positive
def divide(a, b):
    return a / b

print(divide(10, 2))
print(divide(-5, 2))