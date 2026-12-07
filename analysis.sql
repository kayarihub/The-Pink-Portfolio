-- Import beauty_sales.csv as beauty_sales before running (SQLite).
SELECT category, SUM(revenue) AS revenue, SUM(profit) AS gross_profit,
 ROUND(100.0*SUM(profit)/NULLIF(SUM(revenue),0),2) AS margin_pct
FROM beauty_sales GROUP BY category ORDER BY revenue DESC;

SELECT segment, SUM(units) AS units, SUM(revenue) AS revenue
FROM beauty_sales GROUP BY segment ORDER BY revenue DESC;

SELECT product, ROUND(100*(AVG(price)/AVG(competitor)-1),2) AS price_gap_pct
FROM beauty_sales GROUP BY product ORDER BY price_gap_pct DESC;

SELECT month, category, SUM(units) AS demand
FROM beauty_sales GROUP BY month,category ORDER BY month,category;
