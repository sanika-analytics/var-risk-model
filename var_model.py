# var_model.py
import yfinance as yf
import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt
import seaborn as sns

tickers = ['TCS.NS', 'INFY.NS', 'HDFCBANK.NS', 'RELIANCE.NS',
           'WIPRO.NS', 'BAJFINANCE.NS', 'MARUTI.NS',
           'SUNPHARMA.NS', 'ITC.NS', 'NESTLEIND.NS']

prices = yf.download(tickers, start='2021-01-01', end='2024-01-01')['Close']
print("Shape of data:", prices.shape)
print("Missing values per stock:")
print(prices.isnull().sum())
prices = prices.dropna()

returns = prices.pct_change().dropna()
weights = np.full(returns.shape[1], 1 / returns.shape[1])
portfolio_returns = returns.dot(weights)

portfolio_value = 10_000_000  # Rs 1 Crore
confidence = 0.99

# Historical VaR and CVaR
var_threshold = np.percentile(portfolio_returns, 1)
historical_var_99 = -var_threshold
historical_var_rs_99 = historical_var_99 * portfolio_value
cvar_99 = -portfolio_returns[portfolio_returns <= var_threshold].mean()

# Parametric VaR
mu = portfolio_returns.mean()
sigma = portfolio_returns.std()
z_99 = stats.norm.ppf(confidence)   # 2.326
parametric_var_99 = -(mu - z_99 * sigma)

# Rolling 250-day backtest: 1 = loss exceeded VaR that day
flags = []
for i in range(250, len(portfolio_returns)):
    window = portfolio_returns.iloc[i-250:i]
    rolling_var = -np.percentile(window, 1)
    flags.append(-portfolio_returns.iloc[i] > rolling_var)
flags = pd.Series(flags, index=portfolio_returns.index[250:])

# Basel zones are defined on the most recent 250 days
backtest_window = flags.iloc[-250:]
exceptions = int(backtest_window.sum())
exception_rate = exceptions / len(backtest_window) * 100
if exceptions <= 4:
    zone = "GREEN"
elif exceptions <= 9:
    zone = "YELLOW"
else:
    zone = "RED"

print(f"Historical VaR 99%: {historical_var_99*100:.2f}% (Rs {historical_var_rs_99:,.0f})")
print(f"Parametric VaR 99%: {parametric_var_99*100:.2f}%")
print(f"CVaR 99%: {cvar_99*100:.2f}%")
print(f"Exceptions in last 250 days: {exceptions} ({exception_rate:.2f}%)")
print(f"Basel: {zone} ZONE")

# Return distribution with VaR and CVaR
plt.figure(figsize=(12, 5))
plt.hist(portfolio_returns * 100, bins=100, color='steelblue', alpha=0.7)
plt.axvline(-historical_var_99 * 100, color='red', linewidth=2, label='99% Historical VaR')
plt.axvline(-cvar_99 * 100, color='darkred', linestyle='--', label='CVaR (Expected Shortfall)')
plt.title('Portfolio Daily Return Distribution')
plt.xlabel('Daily return (%)')
plt.legend()
plt.tight_layout()
plt.savefig('histogram.png', dpi=150)
plt.close()

# Stock return correlation heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(returns.corr(), annot=True, fmt='.2f', cmap='RdYlGn', center=0)
plt.title('Stock Return Correlation')
plt.tight_layout()
plt.savefig('heatmap.png', dpi=150)
plt.close()
