import numpy as np

def f(x):
    return 1 / (1 + x**2)

# Simpson's 1/3 Rule
def simpson(a, b, n):
    if n % 2 != 0:
        raise ValueError("n must be even for Simpson's 1/3 rule")
    
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = f(x)
    
    result = y[0] + y[-1]
    result += 4 * np.sum(y[1:n:2])   # odd terms
    result += 2 * np.sum(y[2:n-1:2]) # even terms
    result *= h / 3
    
    return result

# Limits
a, b = 0, 10
n = 10  # must be even

approx = simpson(a, b, n)


exact = np.arctan(b) - np.arctan(a)

print("Approximate value (Simpson 1/3 Rule):", approx)
print("Exact value:", exact)
#print("Error:", abs(exact - approx))