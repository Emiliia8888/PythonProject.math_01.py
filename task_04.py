import numpy as np

t = np.array([1, 2, 3, 4, 5])
y = np.array([22, 28, 37, 45, 53])

A = np.column_stack((t, np.ones(len(t))))

k, b = np.linalg.lstsq(A, y, rcond=None)[0]

y6 = k * 6 + b

print(k, b, y6)
