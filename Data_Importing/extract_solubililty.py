import pandas as pd
df = pd.read_csv("Data_Importing/curated-Solubility-dataset.csv")
df = df[["Solubility"]].dropna().round(2).to_csv("Data_Importing/Solubility_only.csv",index=False)
