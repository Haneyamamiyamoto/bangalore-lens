import pandas as pd

df = pd.DataFrame({
    "ward": ["A", "A", "A", "B", "B", "C"],
    "is_unresolved": [True, False, False, True, True, None],
})

def summarize(df):
  summary = pd.DataFrame({
    "type": df.dtypes,
    "missing_percentage": (df.isna().mean() * 100),
    "unique_values": df.nunique(),
  })

  return summary

print(summarize(df))
df = df.dropna()
by_ward = df.groupby("ward")["is_unresolved"].agg(["size", "mean"])
by_ward["mean"] = by_ward["mean"]*100
print(by_ward)

# we filter out wards with very few complints because it makes the data more volatile from the viewers point as minimal changes as affect a lot