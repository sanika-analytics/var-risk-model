# VaR & Risk Analytics Model — 10-Stock NSE Portfolio

<div align="left">
  <img src="https://img.shields.io/badge/Python-FFB000?style=flat-square&logo=python&logoColor=0A0D12" alt="Python" />
  <img src="https://img.shields.io/badge/NumPy_%7C_Pandas_%7C_SciPy-FFB000?style=flat-square&logoColor=0A0D12" alt="NumPy Pandas SciPy" />
  <img src="https://img.shields.io/badge/Basel_Backtest-GREEN_ZONE-2EA043?style=flat-square&labelColor=0A0D12" alt="Basel Green Zone" />
</div>

## Overview

Python market-risk engine computing **99% Historical VaR**, **99% Parametric VaR (`Z = 2.326`)**, **CVaR (Expected Shortfall)**, and a **250-day rolling Basel Traffic Light backtest** across an equally weighted **10-stock NSE portfolio (`₹1 Crore` notional)**.

---

## Portfolio Universe & Data

- **Constituents (10 NSE Large-Caps, Equal Weight 10% each):**
  `TCS.NS` · `INFY.NS` · `HDFCBANK.NS` · `RELIANCE.NS` · `WIPRO.NS` · `BAJFINANCE.NS` · `MARUTI.NS` · `SUNPHARMA.NS` · `ITC.NS` · `NESTLEIND.NS`
- **Sample Window:** `2021-01-01` to `2024-01-01` (`741` trading days via `yfinance`)
- **Notional Exposure:** `₹1,00,00,000` (`₹1 Crore`)
- **Confidence Level:** `99%` (`α = 1%`, `Z = 2.326`)

---

## Empirical Output & Basel Backtest Results

| Metric | Result (`%`) | Rupee Exposure (`₹1 Cr` Notional) |
| :--- | :---: | :---: |
| **99% Historical VaR (1-Day)** | `2.35%` | `₹2,34,697` |
| **99% Parametric VaR (`Z = 2.326`)** | `1.99%` | `₹1,99,000` |
| **99% CVaR / Expected Shortfall** | `2.86%` | `₹2,86,000` |
| **Rolling 250-Day VaR Exceptions** | `2 / 250 days` (`0.80%`) | **Basel `GREEN ZONE`** (`≤ 4` breaches) |

> **Fat-Tail Observation:** Historical 99% VaR (`2.35%`) and Expected Shortfall (`2.86%`) exceed Gaussian Parametric VaR (`1.99%`), capturing empirical negative tail skewness in daily equity returns while maintaining a `0.80%` out-of-sample exception rate within the **Basel Green Zone**.

---

## Output Visualizations

### 1. Portfolio Daily Return Distribution (`99% VaR` & `CVaR`)
![Portfolio Daily Return Distribution](./histogram.png)

### 2. Constituent Return Correlation Matrix
![Stock Return Correlation](./heatmap.png)

---

## Setup & Usage

```bash
pip install yfinance pandas numpy scipy matplotlib seaborn
python var_model.py
```

---

## Author

**Sanika Patil**
PGDM Finance (Batch 2025–2027), N. L. Dalmia Institute of Management Studies & Research
[@sanikapatil-fin](https://github.com/sanikapatil-fin) · [LinkedIn](https://www.linkedin.com/in/sanikapatilfin/) · [sanika.anil.patil@nldalmia.edu.in](mailto:sanika.anil.patil@nldalmia.edu.in)
