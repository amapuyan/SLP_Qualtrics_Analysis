import pandas as pd

df = pd.read_csv("data/raw/labels.csv")

# Delete rows with index 0 and 1
df = df.drop(index=[0, 1])

# Save
df.to_csv("data/clean_output/df.csv", index=False)

