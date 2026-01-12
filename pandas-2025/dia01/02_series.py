# %%

import pandas as pd

idades = [15, 22, 35, 45, 52, 67, 80]

media_idade = sum(idades) / len(idades)

variancia = sum((idade - media_idade) ** 2 for idade in idades) / len(idades)

desvio_padrao = variancia ** 0.5

print(f"A média de idade é: {media_idade}")

print(f"A variância das idades é: {variancia}")

print(f"O desvio padrão das idades é: {desvio_padrao}")

# %%

serie_idades = pd.Series(idades)

serie_idades_estatisticas = serie_idades.describe()

series_var = serie_idades.var()

series_var