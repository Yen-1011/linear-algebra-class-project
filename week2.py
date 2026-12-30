# week2 homework
# problem 2.10(ii)&(iii)
import numpy as np
import matplotlib.pyplot as plt

def F(x, epsilon):
    return np.where(x<0, (1-epsilon)/(1+np.exp(-x)), epsilon+(1-epsilon)/(1+np.exp(-x)))

x_left=np.linspace(-5, -0.001, 500)
x_right=np.linspace(0, 5, 500)
x=np.concatenate([x_left, [np.nan], x_right])

epsilon=0.6
y=F(x, epsilon)
plt.plot(x, y)
plt.grid(True)
plt.xlabel("x")
plt.ylabel("y")
plt.title("(iii)")
plt.show()

