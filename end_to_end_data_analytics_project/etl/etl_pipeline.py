import os
import pandas as pd

RAW_PATH = os.path.join("data", "raw", "SampleSuperstore.csv")
OUT_PATH = os.path.join("data", "processed", "superstore_clean.csv")

def extract() -> pd.DataFrame:
    df = pd.read_csv(RAW_PATH)
    return df

def transform(df: pd.DataFrame) -> pd.DataFrame:
    # Standardize column names 
    df.columns = [c.strip().lower().replace(" ", "_").replace("-", "_") for c in df.columns]

    # Expected columns after rename:
    # ship_mode, segment, country, city, state, postal_code, region,
    # category, sub_category, sales, quantity, discount, profit

    # Basic cleaning
    df = df.dropna()  # drop missing rows (simple & acceptable for take-home)

    # Data type conversions
    df["postal_code"] = df["postal_code"].astype(str)
    df["sales"] = pd.to_numeric(df["sales"], errors="coerce")
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["discount"] = pd.to_numeric(df["discount"], errors="coerce")
    df["profit"] = pd.to_numeric(df["profit"], errors="coerce")
    df = df.dropna(subset=["sales", "quantity", "discount", "profit"])

    # Derived KPI columns
    df["profit_margin"] = df["profit"] / df["sales"]
    df["discount_flag"] = df["discount"].apply(lambda x: 1 if x > 0 else 0)

    # Clean text fields (optional but nice)
    for col in ["ship_mode", "segment", "country", "city", "state", "region", "category", "sub_category"]:
        df[col] = df[col].astype(str).str.strip()

    return df

def load(df: pd.DataFrame) -> None:
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    df.to_csv(OUT_PATH, index=False)

def run():
    df = extract()
    df_clean = transform(df)
    load(df_clean)
    print(f"✅ ETL complete. Rows: {len(df_clean)}")
    print(f"Saved to: {OUT_PATH}")

if __name__ == "__main__":
    run()
