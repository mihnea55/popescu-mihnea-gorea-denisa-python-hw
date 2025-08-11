def pow_func(x: int, y: int) -> int:
    return x ** y

def fib_func(n: int) -> int:
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

def fact_func(n: int) -> int:
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
