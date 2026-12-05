import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent
src = ROOT / "input" / "retail-sales-raw.csv"
out = ROOT / "output"
out.mkdir(exist_ok=True)

df = pd.read_csv(src)
before = len(df)
df = df.drop_duplicates(keep="first").copy()
df["parsed_date"] = pd.to_datetime(df["date"], format="%Y-%m-%d", errors="coerce")
bad_date = df["parsed_date"].isna()
missing_price = df["unit_price"].isna()
bad = bad_date | missing_price
quarantine = df.loc[bad].copy()
quarantine["quarantine_reason"] = [
    "; ".join(reason for flag, reason in [(bad_date.loc[i], "Invalid date"),
                                          (missing_price.loc[i], "Missing unit_price")] if flag)
    for i in quarantine.index
]
clean = df.loc[~bad].copy()
clean["date"] = clean["parsed_date"].dt.strftime("%Y-%m-%d")
clean["region"] = clean["region"].astype(str).str.strip().str.title()
clean["category"] = clean["category"].astype(str).str.strip().str.title()
clean["line_total"] = clean["quantity"] * clean["unit_price"]
clean.loc[clean["returned"] == 1, "line_total"] = 0
clean.drop(columns=["parsed_date"], inplace=True)
quarantine.drop(columns=["parsed_date"], inplace=True)
clean.to_csv(out / "retail-sales-clean.csv", index=False)
quarantine.to_csv(out / "quarantined-records.csv", index=False)
pd.DataFrame([
    ["Input rows", before], ["Exact duplicates removed", before-len(pd.read_csv(src).drop_duplicates())],
    ["Rows after deduplication", len(df)], ["Invalid dates", int(bad_date.sum())],
    ["Missing unit_price", int(missing_price.sum())], ["Quarantined unique rows", len(quarantine)],
    ["Accepted clean rows", len(clean)]
], columns=["metric","value"]).to_csv(out / "quality-log.csv", index=False)
print("Cleaning complete. Review output folder.")
