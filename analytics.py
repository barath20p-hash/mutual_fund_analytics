import os
import pandas as pd


def run_analytics():
    path = os.path.join("data", "processed", "clean_nav.csv")
    df = pd.read_csv(path)
    df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
    df = df.dropna(subset=["nav"])

    summary = pd.DataFrame({
        "metric": ["total_schemes", "mean_nav", "median_nav", "min_nav", "max_nav"],
        "value": [
            len(df),
            round(df["nav"].mean(), 2),
            round(df["nav"].median(), 2),
            round(df["nav"].min(), 2),
            round(df["nav"].max(), 2),
        ],
    })

    os.makedirs("reports", exist_ok=True)
    report_path = os.path.join("reports", "nav_summary.csv")
    summary.to_csv(report_path, index=False)

    top10 = df.sort_values("nav", ascending=False).head(10)
    top10.to_csv(os.path.join("reports", "top10_nav.csv"), index=False)
    print(summary.to_string(index=False))
    print(f"Reports saved in {os.path.abspath('reports')}")


if __name__ == "__main__":
    run_analytics()