def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

# tiny test checks
assert add(2, 3) == 5
assert sub(5, 2) == 3
assert mul(4, 3) == 12
assert div(10, 2) == 5

print("Basic calculator functions all work!")