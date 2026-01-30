import pandas as pd
import numpy as np

df = pd.read_csv('https://raw.githubusercontent.com/guilhermeonrails/data-jobs/refs/heads/main/salaries.csv')

df_limpo = df.dropna()
df_limpo['ano'] = df_limpo['ano'].astype(int)
print(df_limpo.head())


