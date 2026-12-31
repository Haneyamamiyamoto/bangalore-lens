import pandas as pd

toy = pd.DataFrame({
  "ward": ["A","A","A","A","B","B"],
  "is_unresolved": [True,False,False,False,True,False],
})

print(toy)
print(toy.groupby("ward")["is_unresolved"].mean() * 100)