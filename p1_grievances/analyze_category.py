from load import load_grievances
from clean import clean
import matplotlib.pyplot as plt


df = clean(load_grievances(2025))

by_category = df.groupby("category")["is_unresolved"].agg(["size", "mean"])
by_category["mean"] = by_category["mean"] * 100
print(by_category.sort_values("mean", ascending=False).head(10))
city_avg = df["is_unresolved"].mean() * 100
is_relevant = (by_category["size"] >= 200) & (by_category["mean"] >= city_avg) 
relevant = by_category[is_relevant]
print(len(by_category), len(relevant))
worst = relevant.sort_values("mean", ascending=False).head(10)

fig, ax = plt.subplots(figsize = (9,5))
ax.barh(worst.index, worst["mean"])
ax.axvline(9.76, color = "black", linestyle = "--", label = f"City Average ({city_avg:.2f}%)")
ax.invert_yaxis()
ax.set_xlabel("Unresolved complaints (%), wards with at least 200 complaints")
ax.set_title("Complaint types most likely to stay unresolved, 2025")
ax.legend()
fig.tight_layout()
fig.savefig("p1_grievances/worst_categories.png", dpi=150)
plt.show()