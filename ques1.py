import numpy as np

def f(x):
    return 1 / (1 + x**2)
def trapezoidal(a, b, n):
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = f(x)
    result = (h / 2) * (y[0] + 2 * np.sum(y[1:n]) + y[n])
    return result

a, b = 0, 10
n = 10

approx = trapezoidal(a, b, n)

exact = np.arctan(b) - np.arctan(a)

print("Approximate value (Trapezoidal Rule):", approx)
print("Exact value:", exact)
print("Error:", abs(exact - approx))