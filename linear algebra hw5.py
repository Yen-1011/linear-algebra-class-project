# linear algebra hw5
import numpy as np
n_values=[50, 100, 200, 400]

for n in n_values:
    rand=np.random.rand(n, n)
    det_rand=np.linalg.det(rand)
    randn=np.random.randn(n, n)
    det_randn=np.linalg.det(randn)

    print(f"{n:<6}|{det_rand:<15.4e}|{det_randn:<15.4e}")