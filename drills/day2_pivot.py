import pandas as pd

toy = pd.DataFrame({
    "ward": ["A", "A", "A", "B", "B"],
    "category": ["Drain", "Drain", "Light", "Drain", "Light"],
    "is_unresolved": [True, False, False, True, False],
})

print(toy.pivot_table(index="ward", columns="category", values="is_unresolved", aggfunc="mean"))