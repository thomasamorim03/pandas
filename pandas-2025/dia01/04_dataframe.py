# %%
import pandas as pd

idades = [45, 15, 22, 35, 45, 52, 67, 80]

nomes = ["Thomaz", "Ana", "Jorge", "Maria",
          "Marcos", "Julia", "Pedro", "Larissa"]

series_idades = pd.Series(idades)
series_nomes = pd.Series(nomes)

series_idades

# %%

df = pd.DataFrame()
df["idades"] = series_idades    
df["nomes"] = series_nomes

df["idades"]


# %%

df.iloc[-1]["nomes"]