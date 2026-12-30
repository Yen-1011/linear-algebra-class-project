# week 6
import numpy as np

values=[10, 100, 1000, 100000]

for N in values:
    x=np.random.uniform(0, 1, N)
    C=np.maximum(40*x-20, 0)
    C_N=np.mean(C)

print(f"N={N}: estimate C_N:{C_N:.4f}")