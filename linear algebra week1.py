# linear algebra week1
# problem 1.5.39
import numpy as np
import time

n=800
A=np.random.rand(n,n)
b=np.random.rand(n,1)
B=np.random.rand(n,9)

start=time.time()
x1=np.linalg.solve(A,b)
t1=time.time()-start

start=time.time()
x9=np.linalg.solve(A,B)
t9=time.time()-start

print(f"一個b:{t1:.5f}秒")
print(f"九個B:{t9:.5f}秒")