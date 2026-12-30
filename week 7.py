# week 7
import numpy as np
import matplotlib.pyplot as plt

mu=0.0005
sigma=0.001
w=0.8
days=252
v_0=1

x1=np.random.normal(mu, sigma, days)
v_1=v_0*np.cumprod(np.insert(1+w*x1, 0, 1))
print(f"single path:{v_1[-1]:.4f}")

plt.figure()
for _ in range(10):
    x=np.random.normal(mu, sigma, days)
    v=v_0*np.cumprod(np.insert(1+w*x1, 0, 1))
    plt.plot(v)
plt.xlabel("k")
plt.ylabel("vk")
plt.show()

v_252_list=[v_0*np.prod(1+w*np.random.normal(mu, sigma, days)) for _ in range(20)]
print(f"average over 20 paths:{np.mean(v_252_list):.4f}")