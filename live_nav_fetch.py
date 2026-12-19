import os
import requests
import pandas as pd

AMFI_NAV_URL = "https://www.amfiindia.com/spages/NAVAll.txt"


def fetch_amfi_nav(scheme_codes=None):
    response = requests.get(AMFI_NAV_URL, timeout=30)
    response.raise_for_status()

    rows = []
    for line in response.text.splitlines():
        parts = line.split(";")
        if len(parts) >= 6 and parts[0].strip().isdigit():
            code = parts[0].strip()
            if scheme_codes is None or code in scheme_codes:
                rows.append({
                    "scheme_code": code,
                    "scheme_name": parts[3].strip(),
                    "nav": parts[4].strip(),
                    "date": parts[5].strip(),
                })

    df = pd.DataFrame(rows)
    os.makedirs("data/raw", exist_ok=True)
    out_path = os.path.join("data", "raw", "amfi_nav_latest.csv")
    df.to_csv(out_path, index=False)
    print(f"Saved {len(df)} NAV rows to {out_path}")
    return df


if __name__ == "__main__":
    fetch_amfi_nav()