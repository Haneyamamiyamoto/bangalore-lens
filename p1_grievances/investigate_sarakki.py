from load import load_grievances
from clean import clean, CUTOFF

df = clean(load_grievances(2025))
df = df[df["date"] < CUTOFF]


sarakki_data = df[df["ward"] == "Sarakki"]

print(sarakki_data.shape)

sum_by_category = sarakki_data.groupby("category")["is_unresolved"].agg(["size","sum"]).sort_values("sum", ascending=False)

print(sum_by_category)