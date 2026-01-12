# %%
import pandas as pd

df_clientes = pd.read_csv("../data/clientes/clientes.csv", sep=";")
df_clientes


# %%

df_clientes.head(n=10)

# %%
df_clientes.tail(n=5)

# %%

df_clientes.sample(n=5)

# %%
df_clientes.describe()


# %%
df_clientes.shape

# %%
df_clientes.columns

# %%

df_clientes.index


# %%

df_clientes.info()
# %%

df_clientes.dtypes

# %%
df_clientes.describe()
df_clientes.describe()