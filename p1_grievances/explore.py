from load import load_grievances
df = load_grievances(2025)

# here we see that what are the 6 statuses, and how common is each?
print(df["Grievance Status"].value_counts(dropna=False))

# here we see what does the date text look like 
print(df["Grievance Date"].head().to_list())

# here we see which row has no status 

no_staus = df["Grievance Status"].isna()

print(df[no_staus].head())


print(df["Ward Name"].value_counts(dropna=False).head(10))