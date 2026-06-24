import pandas as pd

products = pd.read_csv("products.csv")
outfits = pd.read_csv("outfits.csv")

print("Products Shape:", products.shape)
print("Outfits Shape:", outfits.shape)

print("\nProducts Columns:")
print(products.columns.tolist())

print("\nOutfits Columns:")
print(outfits.columns.tolist())