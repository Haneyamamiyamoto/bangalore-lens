from pathlib import Path
import pandas as pd

RAW = Path(__file__).resolve().parents[1]/"data"/"raw"

def load_grievances(year: int) -> pd.DataFrame:
  path = RAW / f"grievances_{year}.csv"
  if not path.exists(): 
    raise FileNotFoundError(f"Download the {year} file to {path}")
  return pd.read_csv(path)

def summarize(df) -> pd.DataFrame:
  summary = pd.DataFrame({
    "type": df.dtypes,
    "missing_percentage": (df.isna().mean() * 100),
    "uniques": df.nunique(),
  })
  return summary


if __name__ == "__main__":
  df = load_grievances(2025)
  print(df.head())
  df.info(memory_usage="deep")
  print(df.nunique())
  print(summarize(df))
