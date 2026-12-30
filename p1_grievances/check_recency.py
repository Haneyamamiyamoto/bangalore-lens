from load import load_grievances
from clean import clean

df = clean(load_grievances(2025))

df["month"] = df["date"].dt.to_period("M")

by_month = df.groupby("month")["is_unresolved"].agg(["size", "mean"])

print(by_month)

older = df[df["date"] < "2025-05-01"]

by_ward = older.groupby("ward")["is_unresolved"].agg(["size", "mean"])

big = by_ward[by_ward["size"] >= 200]

print(big.sort_values("mean", ascending=False).head(10))