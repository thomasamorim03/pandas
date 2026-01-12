# %%
import pandas as pd

df_transacoes = pd.read_csv("../data/clientes/transacoes.csv", sep=";")

# %%

df_transacoes.dtypes

# %%
df_renomenado = df_transacoes.rename(columns={
                                                "IdTransacao": "cod_transacao",
                                                "DtCriacao": "dthr_criacao"
                                            })

df_renomenado
# %%

df_transacoes.rename(columns={
                                                "IdTransacao": "cod_transacao",
                                                "DtCriacao": "dthr_criacao"
                                            }, inplace=True)
df_transacoes

# %%

lista_campos = ["IdCliente", "QtdePontos"]

df_transacoes[lista_campos].head(5)


# %%

df_transacoes.sort_values(by="QtdePontos", ascending=False).head(10)


# %%

colunas = df_transacoes.columns.tolist()
colunas.sort()
colunas

df_transacoes = df_transacoes[colunas]
df_transacoes.head()