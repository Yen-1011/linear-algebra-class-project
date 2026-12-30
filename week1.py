# week1 homework 
# problem1.11 (iii)
import numpy as np
S=np.array([-0.08, 0.01, -0.02, 0.03, 0.06, 0.12])
for N in [10, 100, 1000, 10000]:
    trial=np.random.choice(S, size=N)
    loss_fraction=sum(trial<0)/N
    average_return=np.mean(trial)

    print(f"N={N}, loss fraction:{loss_fraction}, average return:{average_return:.5f}")