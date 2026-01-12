# %%

import pandas as pd

idades = [45, 15, 22, 35, 45, 52, 67, 80]

series_idades = pd.Series(idades)
series_idades


print(idades[-1])


# %%

series_idades = series_idades.sort_values()

series_idades


# %%

print(series_idades.iloc[::2])