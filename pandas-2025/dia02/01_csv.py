# %%

import pandas as pd

df = pd.read_csv("../data/clientes/clientes.csv", sep=";")

df


# %%


df.to_csv("../data/clientes/clientes_exportados.csv", index=False)


# %%

df.to_parquet("../data/clientes/clientes_exportados.parquet", index=False)


# %%

df_2 = pd.read_parquet("../data/clientes/clientes_exportados.parquet")

df_2
# %%

df.to_excel("../data/clientes/clientes_exportados.xlsx", index=False)

df_3 = pd.read_excel("../data/clientes/clientes_exportados.xlsx")

df_3