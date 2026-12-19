
import os
import pandas as pd


def process_nav_data():
    raw_path = os.path.join("data", "raw", "amfi_nav_latest.csv")
    df = pd.read_csv(raw_path, dtype=str)

    # Combine all columns into one string per row and pull the last numeric token (NAV)
    joined = df.fillna("").agg(" ".join, axis=1)
    nav_extracted = joined.str.extract(r"(\d+(?:\.\d+)?)\s*$")[0]

    df["nav"] = pd.to_numeric(nav_extracted, errors="coerce")
    df = df.dropna(subset=["nav"])

    if "scheme_code" in df.columns:
        df = df.drop_duplicates(subset=["scheme_code"])

    os.makedirs("data/processed", exist_ok=True)
    out_path = os.path.join("data", "processed", "clean_nav.csv")
    cols = [c for c in ["scheme_code", "scheme_name", "nav"] if c in df.columns]
    df[cols].to_csv(out_path, index=False)
    print(f"Saved {len(df)} clean NAV rows to {out_path}")


if __name__ == "__main__":
    process_nav_data()