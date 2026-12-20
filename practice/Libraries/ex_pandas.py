import pandas as pd
df = pd.read_csv("books.csv")
df["price"] = pd.to_numeric(df["price"].str.replace("Â£", ""), errors="coerce")
df = df.drop_duplicates().dropna(subset=["price"])
print(df.describe())
print(df.sort_values("price", ascending=False).head())
print(df['price'].mean())
print((df['price']<20).sum())