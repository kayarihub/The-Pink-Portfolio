<div align="center">

<img src="assets/banner.svg" alt="The Pink Portfolio" width="100%">

![Python](https://img.shields.io/badge/Python-Analytics-DB91AD)
![SQL](https://img.shields.io/badge/SQL-Business_Intelligence-852D50)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-DB91AD)
![Machine Learning](https://img.shields.io/badge/ML-Demand_Forecasting-852D50)

*Where beauty meets business intelligence.*

[![Launch Live Dashboard](https://img.shields.io/badge/Launch-Live_Dashboard-852D50?style=for-the-badge&logo=streamlit&logoColor=white)](https://the-pink-portfolio-n8ig4d7fncmvnwxzcuyrsq.streamlit.app/)

</div>

## 🎀 The concept

A luxury beauty retail analytics case study designed to help merchandising, pricing and supply chain teams translate sales data into actionable decisions.

## ✨ The collection

| Module | Business value |
|---|---|
| Revenue trends | Track monthly category performance |
| Pricing intelligence | Compare simulated competitor prices |
| Profitability | Identify products contributing gross profit |
| Demand forecasting | Estimate next-month unit demand |
| Replenishment | Recommend order quantities using a 20% buffer |
| Customer insights | Compare revenue across three customer segments |

## 🌸 Dataset at a glance

| 576 observations | 8 fictional products | 4 categories | 24 months |
|---|---|---|---|

All data is synthetic and reproducible using random seed 42. No employer or customer records are used. Competitor prices and stock levels are simulated, not market observations.

## 💌 Methodology

Python generates and aggregates sales data. SQL provides reusable business queries. A linear regression model forecasts monthly units per product, with the final three months reserved for chronological holdout evaluation using mean absolute error. The model is then refitted on all available observations for the next-month forecast.

Suggested order = max(0, ceiling(forecast × 1.20) − simulated stock).

Gross profit excludes operating expenses. Forecasts do not explicitly model seasonality, lead times or promotions; this is a demonstration, not a production purchasing system.

## 🪞 Launch the dashboard

```bash
git clone https://github.com/kayarihub/The-Pink-Portfolio.git
cd The-Pink-Portfolio
pip install -r requirements.txt
python model.py
streamlit run app.py
```

Import the generated beauty_sales.csv into SQLite as beauty_sales to run analysis.sql.

## 👜 Repository structure

- app.py — interactive dashboard
- model.py — synthetic dataset and forecasting
- analysis.sql — business intelligence queries
- requirements.txt — dependencies
- .streamlit/config.toml — custom rose theme
- assets/banner.svg — original project branding

## 💗 Business recommendations

Prioritize high-contribution products, investigate large competitor price gaps before changing prices, and review forecast error before placing replenishment orders. These are decision rules for the simulated case study, not validated commercial outcomes.

---

<div align="center">Made for the intersection of luxury, analytics & strategy. ♡</div>
