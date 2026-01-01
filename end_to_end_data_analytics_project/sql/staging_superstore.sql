-- Staging: clean naming + base typing 
SELECT
  [Ship Mode]      AS ship_mode,
  Segment          AS segment,
  Country          AS country,
  City             AS city,
  State            AS state,
  CAST([Postal Code] AS VARCHAR(20)) AS postal_code,
  Region           AS region,
  Category         AS category,
  [Sub-Category]   AS sub_category,
  CAST(Sales AS DECIMAL(18,2)) AS sales,
  CAST(Quantity AS INT) AS quantity,
  CAST(Discount AS DECIMAL(5,2)) AS discount,
  CAST(Profit AS DECIMAL(18,2)) AS profit
FROM raw_superstore;
