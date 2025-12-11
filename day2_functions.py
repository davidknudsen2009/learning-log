def is_even(n):
    return n % 2 == 0

def sum_to_n(n):
    return sum(range(1, n+1))

def factorial(n):
    result = 1
    for i in range(1, n+1):
        result *= i
    return result

# tests
assert is_even(10) is True
assert is_even(7) is False
assert sum_to_n(5) == 15
assert factorial(5) == 120

print("Day 2 function tests passed!")