import pandas as pd

raw = pd.DataFrame({
    "Ward Name": [" A", "A ", "B"],
    "Grievance Status": ["Closed", "Registered", "ReOpen"],
    "Grievance Date": ["2025-01-05 10:30:00", "2025-03-10 09:00:00", "2025-06-01 11:15:00"],
})



def clean(df):
  UNRESOLVED = ["Registered", "ReOpen"]
  out = df.rename(columns={
    "Ward Name": "ward",
    "Grievance Status": "status",
    "Grievance Date": "date",
  },errors="raise")
  out["date"] =  pd.to_datetime(out["date"])
  out["ward"] = out["ward"].str.strip(" ")
  out["is_unresolved"] = out["status"].isin(UNRESOLVED)

  return out

CUTOFF = "2025-05-01"

df = clean(raw)
df = df[df["date"] < CUTOFF]
by_ward = df.groupby("ward")["is_unresolved"].agg(["mean"])
by_ward["mean"] = by_ward["mean"] * 100
print(by_ward)

