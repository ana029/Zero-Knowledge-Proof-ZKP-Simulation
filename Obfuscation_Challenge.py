
# 1. Original clean function
def fibonacci(n):
    """Simple Fibonacci function"""
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b

# 2. Manual Obfuscation (Lexical Renaming)
def X1(z):
    """Manually obfuscated Fibonacci function"""
    if z <= 1:
        return z
    q, w = 0, 1
    for _ in range(z - 1):
        q, w = w, q + w
    return w

# 3. Automatic Obfuscation (Simulated Output of PyMinifier)
# Type: Minification + renaming + lambda transformation
def f(n):
    return n if n <= 1 else (__import__('functools')
           .reduce(lambda x, y: (x[1], x[0] + x[1]),
                   range(n - 1), (0, 1))[1])

if __name__ == "__main__":
    value = 10

    print("Fibonacci results for n =", value)
    print("---------------------------------")
    print("Original:               ", fibonacci(value))
    print("Manual obfuscation:     ", X1(value))
    print("Automatic obfuscation:  ", f(value))

    print("\nExplanation:")
    print("• Manual obfuscation = variable renaming (lexical obfuscation)")
    print("• Automatic obfuscation = minification + renaming + lambda transformation")
