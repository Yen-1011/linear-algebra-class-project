# 線代期末報告
import yfinance as yf
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

tickers=['0050.TW', '006208.TW', '0052.TW', '0056.TW', '00940.TW', '00679B.TWO']
data=yf.download(tickers, start='2024-04-01', auto_adjust=True)['Close'] #因為00940在2024-04-01上市，故從那天開始計算

returns=data.pct_change().dropna()
returns=returns[tickers]

R=(returns-returns.mean())/returns.std()
T, N=R.shape
print(f"期間：{returns.index[0].date()}至{returns.index[-1].date()}")
print(f"資料數量T={T} 個交易日, ETF數量N={N} 檔\n")

# 風險降維實證
C=(R.values.T @ R.values)/(T - 1)
print("\n[相關係數矩陣 C]:")
print(pd.DataFrame(C, index=tickers, columns=tickers).round(3))

U, S, Vt=np.linalg.svd(R.values, full_matrices=False)

var_ratio=(S**2)/np.sum(S**2)
cum_var_ratio=np.cumsum(var_ratio)

svd_summary=pd.DataFrame({
    'Singular Value (sigma)':S.round(3),
    'Explained Variance (%)':(var_ratio*100).round(2),
    'Cumulative Variance (%)':(cum_var_ratio*100).round(2)
}, index=[f'PC{i+1}' for i in range(N)])
print("\n[SVD主成分解釋變異表]:")
print(svd_summary)

V=Vt.T
loadings=pd.DataFrame(V[:, :2], index=tickers, columns=['PC1', 'PC2']).round(3)
print("\n[前兩大主成分權重 (右奇異向量V)]:")
print(loadings)

plt.figure(figsize=(7, 4))
plt.bar(range(1, N+1), var_ratio*100, alpha=0.7, label='Individual')
plt.plot(range(1, N+1), cum_var_ratio*100, marker='o', color='red', label='Cumulative')
plt.title('SVD Scree Plot (Explained Variance Ratio)')
plt.xlabel('Principal Component')
plt.ylabel('Variance Explained (%)')
plt.xticks(range(1, N+1), [f'PC{i}' for i in range(1, N+1)])
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()

# 績效歸因實證
ones=np.ones((T, 1))
A=np.hstack([ones, returns[['0050.TW', '00679B.TWO']].values])
A_pinv=np.linalg.pinv(A)
targets=['0052.TW', '0056.TW', '00940.TW', '006208.TW']
results=[]

for target in targets:
    b=returns[target].values
    x_hat=A_pinv@b 
    
    b_hat=A@x_hat
    ss_res=np.sum((b-b_hat)**2)
    ss_tot=np.sum((b-np.mean(b))**2)
    r2=1-(ss_res/ss_tot)
    
    results.append({
        'Target ETF':target,
        'Daily Alpha':round(x_hat[0], 6),
        'Annual Alpha(%)':round(x_hat[0]*252*100, 2),
        'Beta (0050)':round(x_hat[1], 3),
        'Beta (00679B)':round(x_hat[2], 3),
        'R^2':round(r2, 3)
    })

print("\n[績效歸因結果表]:")
print(pd.DataFrame(results).to_string(index=False))