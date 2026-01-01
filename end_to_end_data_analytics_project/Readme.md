# End-to-End Retail Analytics Pipeline (Superstore)

## Overview
This solo project demonstrates an end-to-end analytics workflow using a real retail Superstore dataset:
- Python ETL (cleaning + KPI enrichment)
- SQL modeling (staging + KPI fact logic)
- KPI analysis in Jupyter for business insights

## Dataset
Source: Sample Superstore dataset (retail transactions).
Columns include region/category sales, discounts, and profit.

## Business Questions Answered
- Which regions drive the most revenue and profit?
- Which sub-categories contribute the most profit?
- How do discounts affect profitability?

## Pipeline
### 1) Extract
Reads raw CSV from `data/raw/SampleSuperstore.csv`

### 2) Transform
- Standardizes column names
- Cleans missing values and converts data types
- Adds KPI fields: `profit_margin`, `discount_flag`

### 3) Load
Writes cleaned dataset to `data/processed/superstore_clean.csv`

## SQL Modeling (Conceptual)
- `sql/staging_superstore.sql` standardizes raw fields
- `sql/fact_sales_kpis.sql` produces KPI-ready aggregates

## How to Run
```bash
python etl/etl_pipeline.py
