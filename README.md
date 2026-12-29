# VaR Risk Model

Python risk-analytics tool for computing **99% Historical VaR**, **Parametric VaR**, **CVaR (Expected Shortfall)**, and a **Basel 250-day rolling backtest** on an equally weighted 10-stock NSE portfolio.

## Key Features
- **Data:** Fetches 3 years of daily closing prices (`2021-01-01` to `2024-01-01`) for 10 NSE stocks using `yfinance`.
- **Risk Metrics (99% Confidence, ₹1 Crore Portfolio):**
  - Historical Value at Risk (VaR) in % and ₹
  - Parametric VaR (normal distribution)
  - Conditional VaR (CVaR / Expected Shortfall)
- **Basel Backtesting:** Rolling 250-day VaR exception count and Basel Traffic Light zone classification (`GREEN`, `YELLOW`, `RED`).
- **Visualizations:** Generates `histogram.png` (return distribution with VaR & CVaR) and `heatmap.png` (stock return correlation matrix).

## Usage
```bash
pip install yfinance pandas numpy scipy matplotlib seaborn
python var_model.py
```
