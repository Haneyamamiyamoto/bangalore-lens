import matplotlib.pyplot as plt
from load import load_grievances
from clean import clean, CUTOFF

df = clean(load_grievances(2025))
df = df[df["date"] < CUTOFF]

by_ward = df.groupby("ward")["is_unresolved"].agg(["size", "mean"])

wards = by_ward[by_ward["size"] >= 200].sort_values("mean", ascending=False).head(10).index

cats = df["category"].value_counts().head(6).index
print(cats)

share = df.pivot_table(index="ward", columns="category", values="is_unresolved", aggfunc="mean") * 100

count = df.pivot_table(index="ward" , columns="category", values="is_unresolved", aggfunc="count")

grid = share.where(count >= 20).loc[wards, cats]

print(grid.round(1))

fig, ax = plt.subplots(figsize=(10,6))
image = ax.imshow(grid,cmap="Reds", vmin=0, vmax=40, aspect="auto")
ax.set_facecolor("lightgrey")
ax.set_xticks(range(len(cats)), cats, rotation=30, ha="right")
ax.set_yticks(range(len(wards)), wards)
fig.colorbar(image, label="Unresolved (%), 40 or more is darkest,grey = fewer than 20 complaints")
ax.set_title("Where the worst wards struggle, filed January to April 2025")
fig.tight_layout()
fig.savefig("p1_grievances/heatmap.png", dpi=150)
plt.show()