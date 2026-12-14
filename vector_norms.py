import numpy as np

x = np.array([1, -2, 3])

# L1 norm
l1 = np.sum(np.abs(x))

# L2 norm
l2 = np.sqrt(np.sum(x**2))

# Infinity norm
linf = np.max(np.abs(x))

print("L1 norm:", l1)
print("L2 norm:", l2)
print("Infinity norm:", linf)