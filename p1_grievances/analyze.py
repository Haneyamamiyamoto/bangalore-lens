from load import load_grievances
from clean import clean
import matplotlib.pyplot as plt

df = clean(load_grievances(2025))

by_ward = df.groupby("ward")["is_unresolved"].agg(["size","mean"])
by_ward["mean"] = by_ward["mean"] *100
print(by_ward.sort_values("mean", ascending=False).head(10))
print(by_ward.loc["Horamavu"])

is_big = by_ward["size"] >= 200
big = by_ward[is_big]
print(len(by_ward), len(big))
worst = big.sort_values("mean", ascending=False).head(10)

fig, ax = plt.subplots(figsize=(9,5))
ax.barh(worst.index, worst["mean"])
ax.axvline(9.76, color="black", linestyle = "--", label = "City average (9.76%)")
ax.invert_yaxis()
ax.set_xlabel("Unresolved complaints (%), wards with at least 200 or above complaints")
ax.set_title("Wards with the highest share of unresolved complaints, 2025")
ax.legend()
fig.tight_layout()
fig.savefig("p1_grievances/worst_wards.png", dpi=150)
plt.show()