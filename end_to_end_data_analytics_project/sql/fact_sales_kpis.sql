-- Fact/KPI layer
SELECT
  region,
  category,
  sub_category,
  SUM(sales)  AS total_sales,
  SUM(profit) AS total_profit,
  AVG(discount) AS avg_discount,
  CASE WHEN SUM(sales) = 0 THEN 0
       ELSE SUM(profit) / SUM(sales)
  END AS profit_margin
FROM staging_superstore
GROUP BY region, category, sub_category;
