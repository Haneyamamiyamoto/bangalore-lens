import numpy as np
from load import load_grievances
from clean import clean, CUTOFF

df = clean(load_grievances(2025))

df = df[df["date"] < CUTOFF]
rng = np.random.default_rng(42)
def bootstrap_ward(df,ward_name):
  ward = df[df["ward"] == ward_name]["is_unresolved"].to_numpy()



  samples = rng.choice(ward, size=(10_000, len(ward)))

  print(samples.shape)
  print(samples)

  shares = samples.mean(axis=1)*100
  
  return shares


gap = bootstrap_ward(df,"Sarakki") - bootstrap_ward(df,"Shanthala Nagar")
low, high = np.percentile(gap, [2.5,97.5])
print(low,high)