import pandas as pd
import numpy as np

# Criar um novo DataFrame (uma "tabela") com as colunas 'nome' e 'salario'
df_salarios = pd.DataFrame({
    'nome': ['Ana', 'Bruno', 'Carlos', 'Daniele', 'Val'],
    # np.nan representa um valor ausente (nulo) no pandas/NumPy
    'salario': [4000, np.nan, 5000, np.nan, 100000]
})

# fillna(...) preenche os valores nulos (NaN) usando uma regra.
# Aqui vamos criar colunas novas com estratégias diferentes:
#
# 1) Preencher com a MÉDIA (mean):
# - mean() calcula a média dos salários ignorando NaN
# - round(2) arredonda para 2 casas decimais
# Observação: a média é sensível a outliers (ex.: 100000 "puxa" a média para cima).
df_salarios['salario_media'] = df_salarios['salario'].fillna(df_salarios['salario'].mean().round(2))

# 2) Preencher com a MEDIANA (median):
# - median() é o valor "do meio" quando ordenamos os salários
# Observação: a mediana costuma ser mais robusta a outliers do que a média.
df_salarios['salario_mediana'] = df_salarios['salario'].fillna(df_salarios['salario'].median())

# Mostra o DataFrame resultante com as duas novas colunas
print(df_salarios)
print('--------------------------------')