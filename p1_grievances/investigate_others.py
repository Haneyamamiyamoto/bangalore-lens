from load import load_grievances
from clean import clean

df = clean(load_grievances(2025))

is_others = df["category"] == "Others"
others = df[is_others]

print(len(others))

print(others["status"].value_counts())

print(others["sub_category"].value_counts().head(10))
print(others["remarks"].value_counts().head(10))

print(others["date"].dt.to_period("M").value_counts().sort_index())