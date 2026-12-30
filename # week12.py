# week12 
import numpy as np

theta=0.5

for n in [10, 100, 1000]:
    samples=np.random.uniform(-theta, theta, size=n)
    theta_hat=np.max(np.abs(samples))
    print(f"n={n:4d}, theta_hat={theta_hat:.5f}, 誤差={abs(theta-theta_hat):.5f}")