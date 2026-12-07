

import pandas as pd
df = pd.read_csv("Data_Importing/Solubility_only.csv")
unique_list = df['Solubility'].dropna().unique().tolist()
