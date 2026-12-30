# week3 homework
# problem 3.9
# (i)
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import math
import yfinance as yf

ticker="2330.TW"
data=yf.download(ticker, period="1y")
price=data["Close"][ticker]

plt.figure(figsize=(10, 4))
plt.plot(price, color="red")
plt.xlabel("Date")
plt.ylabel("Price")
plt.grid(True)
plt.show()

# (ii)
log_return=np.log(price/price.shift(1)).dropna().values
sample_mean=np.mean(log_return)
variance=np.var(log_return, ddof=1)
standard_dev=np.sqrt(variance)

print(f"sample mean: {sample_mean:.5f}")
print(f"sample variance: {variance:.5f}")

# (iii)
fig, axes=plt.subplots(1, 2, figsize=(14, 5))
axes[0].hist(log_return, bins=35, density=True, alpha=0.7, color="blue", edgecolor="black", label="log return")
x_axis=np.linspace(min(log_return),max(log_return), 250)
pdf_fit=(1/(standard_dev*math.sqrt(2*math.pi)))*np.exp(-0.5*((x_axis-sample_mean)/standard_dev)**2)
axes[0].plot(x_axis, pdf_fit, "r-", lw=2, label=r"Fitted $\mathcal{N}(\mu, \sigma^2)$")
axes[0].set_title('Histogram of TSMC Log-Returns vs Fitted Normal PDF')
axes[0].set_xlabel("Daily log return")
axes[0].set_ylabel("Density")
axes[0].legend()

n=len(log_return)
sorted_return=np.sort(log_return)
standardized_return= (sorted_return-sample_mean)/standard_dev
theoretical_quantiles=np.sort(np.random.normal(0, 1, n))

axes[1].scatter(theoretical_quantiles, standardized_return, color='blue', alpha=0.7)
min_val=min(min(standardized_return), -3)
max_val=max(max(standardized_return), 3)
axes[1].plot([min_val, max_val], [min_val, max_val], 'r--', label='Theoretical Normal Line')
axes[1].set_title('Normal Q-Q Plot of TSMC Daily Log-Returns')
axes[1].set_xlabel('Theoretical Quantiles')
axes[1].set_ylabel('Sample Quantiles (Standardized)')
axes[1].legend()
axes[1].grid(True)

plt.show()