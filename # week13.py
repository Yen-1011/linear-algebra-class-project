# week13
import numpy as np
import matplotlib.pyplot as plt

n, k=100, 1000
mu, sigma=0.5, 1/np.sqrt(12)

samples=np.random.uniform(0, 1, size=(k, n))
Z=np.sqrt(n)*(np.mean(samples, axis=1)-mu)/sigma

plt.hist(Z, bins=30, density=True, alpha=0.6, edgecolor='black')
x = np.linspace(-4, 4, 200)
plt.plot(x, (1/np.sqrt(2*np.pi))*np.exp(-0.5*x**2))
plt.show()