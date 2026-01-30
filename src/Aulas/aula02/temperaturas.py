import pandas as pd
import numpy as np

# Cria um DataFrame com dias da semana e temperaturas
df_temperaturas = pd.DataFrame ({
    'Dia': ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta', 'Sábado', 'Domingo'],
    # np.nan representa uma temperatura ausente (nula)
    'Temperatura': [30, np.nan, np.nan, 28, 21, 18, 15]
})

# ffill() (forward fill) preenche NaN com o último valor válido anterior
df_temperaturas['preenchido_ffill'] = df_temperaturas['Temperatura'].ffill()
# bfill() (backward fill) preenche NaN com o próximo valor válido posterior
df_temperaturas['preenchido_bfill'] = df_temperaturas['Temperatura'].bfill()
print(df_temperaturas)