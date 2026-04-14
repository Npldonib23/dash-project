import pandas as pd

df1 = pd.read_csv("data/file1.csv")
df2 = pd.read_csv("data/file2.csv")
df3 = pd.read_csv("data/file3.csv")

df = pd.concat([df1, df2, df3], ignore_index=True)

df = df[df["product"] == "Pink Morsels"]

df["Sales"] = df["quantity"] * df["price"]

df = df[["Sales", "date", "region"]]
df.columns = ["Sales", "Date", "Region"]

df.to_csv("data/output.csv", index=False)

print("Done")