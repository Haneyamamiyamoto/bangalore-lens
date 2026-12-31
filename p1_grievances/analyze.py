from load import load_grievances
from clean import clean, CUTOFF
import matplotlib.pyplot as plt

df = clean(load_grievances(2025))
df = df[df["date"] <= CUTOFF]
print(df.shape)

by_ward = df.groupby("ward")["is_unresolved"].agg(["size","mean"])
by_ward["mean"] = by_ward["mean"] *100
print(by_ward.sort_values("mean", ascending=False).head(10))
print(by_ward.loc["Horamavu"])

is_big = by_ward["size"] >= 200
big = by_ward[is_big]
print(len(by_ward), len(big))
worst = big.sort_values("mean", ascending=False).head(10)
city_avg = df["is_unresolved"].mean() * 100
fig, ax = plt.subplots(figsize=(9,5))
ax.barh(worst.index, worst["mean"])
ax.axvline(city_avg, color="black", linestyle = "--", label = f"City average ({city_avg:.2f}%)")
ax.invert_yaxis()
ax.set_xlabel("Unresolved complaints (%), wards with at least 200 or above complaints")
ax.set_title("Wards with the highest share of unresolved complaints, filed January to April 2025")
ax.legend()
fig.tight_layout()
fig.savefig("p1_grievances/worst_wards.png", dpi=150)
plt.show()