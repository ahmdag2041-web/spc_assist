
import pandas as pd


df = pd.read_csv("C:\\Users\\ASUS\\Desktop\\Kitap1.csv")
print(df)

subgroups = {}

for name, group in df.groupby("subgroup"):
    subgroups[name] = group["value"].tolist()

print(type(subgroups))