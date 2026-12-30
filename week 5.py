# week 5
import matplotlib.pyplot as plt
import numpy as np
import yfinance as yf
import pandas as pd

tickers=["2330.TW", "2454.TW", "0050.TW", "3661.TW", "2886.TW"]
tickers_list=list(tickers)
data=yf.download(tickers_list, period="1y")['Close']

returns=data.pct_change()
sample_mean=returns.mean()
sample_variance=returns.var(ddof=1)
sample_std=returns.std(ddof=1)
print(f'sample mean:{[f"{x:.5f}" for x in sample_mean[tickers_list].values]}')
print(f'sample variance:{[f"{x:.5f}" for x in sample_variance[tickers_list].values]}')
print(f'sample std dev:{[f"{x:.5f}" for x in sample_std[tickers_list].values]}')

# mean-std deviation diagram
plt.figure(figsize=(10, 6))
for ticker in tickers:
    x=sample_std[ticker]
    y=sample_mean[ticker]
    plt.scatter(x, y, s=120, label=ticker)
    plt.annotate(f"{ticker}", (x, y), textcoords="offset points", xytext=(8,5), fontsize=10)
plt.title("Mean-Standard Deviation Diagram", fontsize=16)
plt.xlabel("sample standard deviation", fontsize=12)
plt.ylabel("sample mean", fontsize=12)
plt.show()