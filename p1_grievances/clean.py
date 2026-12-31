import pandas as pd
from load import load_grievances

UNRESOLVED = ["Registered", "In Progress", "ReOpen", "Long Term Solution"]
CUTOFF = "2025-05-01"
def clean(df: pd.DataFrame) -> pd.DataFrame:
  out = df.drop(columns=["Staff Name"])
  out = out.rename(columns={
    "Complaint ID": "complaint_id",
    "Category": "category",
    "Sub Category": "sub_category",
    "Ward Name": "ward",
    "Grievance Date": "date",
    "Grievance Status": "status",
    "Staff Remarks": "remarks",
  })
  out["date"] = pd.to_datetime(out["date"])
  out["ward"] = out["ward"].str.strip()
  out["is_unresolved"] = out["status"].isin(UNRESOLVED)
  return out

if __name__ == "__main__":
  df = clean(load_grievances(2025))

  print(df.dtypes)
  print(df["date"].min(), df["date"].max())
  print(df["is_unresolved"].mean() *100)
  print(df["ward"].value_counts().head(10))