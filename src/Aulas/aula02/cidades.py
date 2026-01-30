import pandas as pd
import numpy as np

# Cria um DataFrame (uma "tabela") com as colunas 'nome' e 'cidade'
df_cidades = pd.DataFrame ({
    'nome': ['Ana', 'Bruno', 'Carlos', 'Daniele', 'Val'],
    # np.nan representa um valor ausente (nulo) no pandas/NumPy
    'cidade': ['São Paulo', np.nan, 'Curitiba', np.nan, 'Belém']
})

# fillna(...) preenche valores ausentes (NaN) com um valor padrão
# Aqui criamos uma nova coluna com a cidade preenchida quando estiver faltando
df_cidades['cidade_preenchida'] = df_cidades['cidade'].fillna('Não Informado')
print(df_cidades)