from turtle import title
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Lê um arquivo CSV diretamente de uma URL e cria um DataFrame (tabela) do pandas
df = pd.read_csv('https://raw.githubusercontent.com/guilhermeonrails/data-jobs/refs/heads/main/salaries.csv')

# df.shape retorna (linhas, colunas). Aqui estamos separando em duas variáveis.
linhas, colunas = df.shape[0], df.shape[1]
print('--------------------------------')
print("Linhas: ",linhas)
print("Colunas: ",colunas)

# Dicionário para renomear colunas do inglês para português
renomear_colunas = { 
    'work_year': 'ano',
    'experience_level': 'nivel_experiencia',
    'employment_type': 'contrato',
    'job_title': 'cargo',
    'salary': 'salário',
    'salary_currency': 'moeda',
    'salary_in_usd': 'usd',
    'employee_residence': 'residencia',
    'remote_ratio': 'remoto',
    'company_location': 'localizacao_empresa',
    'company_size': 'tamanho_empresa'
}
# Renomeia as colunas do DataFrame (inplace=True altera o próprio df)
df.rename(columns=renomear_colunas, inplace=True)

# Tradução dos níveis de experiência (códigos -> texto)
renomear_coluna_experiencia = {
    'EN': 'Estagiário',
    'MI': 'Junior',
    'SE': 'Pleno',
    'EX': 'Sênior'
}
# Substitui valores na coluna 'nivel_experiencia' (sem inplace para evitar Copy-on-Write)
df['nivel_experiencia'] = df['nivel_experiencia'].replace(renomear_coluna_experiencia)

# Tradução dos tipos de contrato (códigos -> texto)
renomear_coluna_contrato = {
    'FT': 'Contrato a Termo',
    'PT': 'Contrato de Prazo Determinado',
    'CT': 'Contrato de Trabalho Temporário',
    'FL': 'Freelance'
}
# Substitui valores na coluna 'contrato'
df['contrato'] = df['contrato'].replace(renomear_coluna_contrato)


# Tradução do trabalho remoto (percentual -> categoria)
# Normalmente 'remote_ratio' vem como 0, 50 ou 100 (0% remoto, híbrido, 100% remoto)
renomear_coluna_remoto = {
    100: 'Remoto',
    0: 'Presencial',
    50: 'Híbrido'
}
# Garante que a coluna seja numérica (int) antes de substituir, para bater com as chaves do dicionário
df['remoto'] = df['remoto'].astype(int).replace(renomear_coluna_remoto)

#print('--------------------------------')
# value_counts() mostra a contagem de cada categoria/valor na coluna
#print(df['nivel_experiencia'].value_counts())
#print(df['contrato'].value_counts())
#print(df['cargo'].value_counts())
#print(df['salário'].value_counts())
#print(df['moeda'].value_counts())
#print(df['usd'].value_counts())
#print(df['residencia'].value_counts())
#print(df['remoto'].value_counts())
#print(df['localizacao_empresa'].value_counts())
#print(df['tamanho_empresa'].value_counts())
#print('--------------------------------')
# head() mostra as primeiras linhas da tabela
df.head()
#print(df.head())
#print('--------------------------------')
# info() mostra tipos das colunas e valores não-nulos (ótimo para checar estrutura)
df.info()
#print('--------------------------------')
# describe() traz estatísticas descritivas (média, min, max, quartis...) das colunas numéricas
df.describe()
#print(df.describe())
#print('--------------------------------')
# isnull() retorna uma tabela booleana indicando onde há valores nulos (True/False)
df.isnull()
#print(df.isnull())
#print('--------------------------------')
# sum() em cima de isnull() conta quantos nulos existem em cada coluna
df.isnull().sum()
#print(df.isnull().sum())
#print('--------------------------------')

# unique() mostra todos os valores distintos existentes na coluna
df['ano'].unique()

#print(df['ano'].unique())
#print('--------------------------------')

# Filtra e mostra apenas as linhas que possuem pelo menos um valor nulo em qualquer coluna
df[df.isnull().any(axis=1)]
#print(df[df.isnull().any(axis=1)])


print('-------------LIMPEZA DE DADOS-------------------')

df_limpo = df.dropna().copy()

df_limpo.info()
df_limpo.isnull().sum()

df_limpo['ano'] = df_limpo['ano'].astype(int)

df_limpo.info()

df_limpo.head()
print(df_limpo.head())


print('------- AGUARDE A EXIBIÇÃO DOS GRÁFICOS --------')
'''
# Tema escuro e paleta
sns.set_theme(style="darkgrid", palette="husl", font_scale=1.1)

# Tipografia profissional: fonte limpa e tamanhos para boa leitura
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['DejaVu Sans', 'Segoe UI', 'Arial'],
    'axes.titlesize': 11,
    'axes.labelsize': 10,
    'xtick.labelsize': 9,
    'ytick.labelsize': 9,
})

# Figura e fundo
fig, axes = plt.subplots(3, 3, figsize=(14, 10))
fig.patch.set_facecolor('#1a1a1a')
fig.suptitle('Dashboard — Salários em TI (USD)', fontsize=14, fontweight='bold', color='white', y=1.02)

# Estilo profissional em todos os subplots: fundo, texto e grade
for ax in axes.flat:
    ax.set_facecolor('#2d2d2d')
    ax.tick_params(colors='#e0e0e0', labelsize=9)
    ax.xaxis.label.set_color('#f0f0f0')
    ax.yaxis.label.set_color('#f0f0f0')
    ax.title.set_color('#ffffff')
    ax.title.set_fontsize(11)
    ax.grid(visible=True, alpha=0.25, color='gray')
    for spine in ax.spines.values():
        spine.set_color('#555555')
    # Legenda (se existir) com texto legível
    leg = ax.get_legend()
    if leg is not None:
        leg.get_frame().set_facecolor('#2d2d2d')
        for t in leg.get_texts():
            t.set_color('white')

# 1) Distribuição de Senioridade
df_limpo['nivel_experiencia'].value_counts().plot(
    kind='bar', title='Distribuição de Senioridade', ax=axes[0, 0]
)

# 2) Salário médio por nível de experiência
ordem = df_limpo.groupby('nivel_experiencia')['usd'].mean().sort_values(ascending=False).index
sns.barplot(data=df_limpo, x='nivel_experiencia', y='usd', order=ordem, ax=axes[0, 1])
axes[0, 1].set_title('Salário médio (USD) por nível de experiência')
axes[0, 1].set_xlabel('Nível de experiência')
axes[0, 1].set_ylabel('Salário (USD)')

# 3) Proporção do tipo de trabalho (Remoto / Híbrido / Presencial)
# --- IMPORTANTE PARA ESTUDO: Por que usamos Matplotlib aqui e não Plotly? ---
# Plotly (px.pie) e Matplotlib (axes[i,j]) são bibliotecas diferentes. Um gráfico
# feito com Plotly abre em outra janela (navegador/janela interativa) e NÃO pode
# ser "colocado" dentro de um axes do Matplotlib. Para que o pizza apareça NO MESMO
# painel que os outros gráficos (no grid 3x3), precisamos usar o método do
# Matplotlib: axes[0, 2].pie(...). Assim mantemos tudo na mesma figura e no mesmo
# estilo (fundo escuro, cores, etc.). Plotly é ótimo para gráficos interativos
# em dashboards web; para vários gráficos juntos numa janela, Matplotlib/Seaborn
# com subplots é a solução.
remote_count = df_limpo['remoto'].value_counts().reset_index()
remote_count.columns = ['Tipo Trabalho', 'Quantidade']
n_fatias = len(remote_count)
cores_pie = ['#4ecdc4', '#ff6b6b', '#45b7d1', '#96ceb4', '#ffeaa7'][:n_fatias]  # cores do tema
wedges, texts, autotexts = axes[0, 2].pie(
    remote_count['Quantidade'],
    labels=remote_count['Tipo Trabalho'],
    autopct='%1.1f%%',
    colors=cores_pie,
    startangle=90,
    explode=[0.02] * n_fatias,
    textprops=dict(color='#f0f0f0', size=9)
)
for t in autotexts:
    t.set_color('#1a1a1a')
    t.set_fontweight('bold')
axes[0, 2].set_title('Proporção do Tipo de Trabalho')

# 4) Top 10 cargos com maior salário médio
salario_por_cargo = df_limpo.groupby('cargo')['usd'].mean().nlargest(10)
order_top10 = salario_por_cargo.index.tolist()
df_top10 = df_limpo[df_limpo['cargo'].isin(order_top10)]
sns.barplot(data=df_top10, x='usd', y='cargo', order=order_top10, ax=axes[1, 0])
axes[1, 0].set_title('Top 10 cargos com maior salário médio')
axes[1, 0].set_xlabel('Salário (USD)')
axes[1, 0].set_ylabel('Cargo')

# 5) Distribuição de salários anuais
sns.histplot(data=df_limpo['usd'], bins=50, kde=True, ax=axes[1, 1], color='steelblue', edgecolor='white', alpha=0.85)
axes[1, 1].set_title('Distribuição de Salários Anuais')
axes[1, 1].set_xlabel('Salário (USD)')
axes[1, 1].set_ylabel('Frequência')

# 6) Boxplot salário
sns.boxplot(x=df_limpo['usd'], ax=axes[2, 0])
axes[2, 0].set_title('BoxPlot Salário')
axes[2, 0].set_xlabel('Salário (USD)')


# 7) Boxplot salário por nível
ordem_nivel = ['Junior', 'Pleno', 'Sênior', 'Estagiário']
sns.boxplot(x='nivel_experiencia', y='usd', data=df_limpo, order=ordem_nivel, ax=axes[2, 1], palette='Set2', hue='nivel_experiencia')
axes[2, 1].set_title('Distribuição Salarial por Nível')
axes[2, 1].set_xlabel('Nível de experiência')
axes[2, 1].set_ylabel('Salário (USD)')

# Reforça grade suave e legendas após desenhar os gráficos (melhor leitura)
for ax in axes.flat:
    ax.grid(visible=True, alpha=0.2, color='gray', linestyle='-')
    leg = ax.get_legend()
    if leg is not None:
        leg.get_frame().set_facecolor('#2d2d2d')
        for t in leg.get_texts():
            t.set_color('#f0f0f0')

plt.tight_layout()
plt.show()'''

# --- Dashboard Plotly: todos os gráficos do Matplotlib no mesmo estilo escuro ---
# Grid 3x3 com: senioridade, salário por nível, pie tipo trabalho, top 10 cargos,
# histograma, boxplot salário, boxplot por nível, salário por residência (Data Scientist).

# Dados para os gráficos
senioridade = df_limpo['nivel_experiencia'].value_counts().reset_index()
senioridade.columns = ['nivel', 'quantidade']
ordem_nivel = df_limpo.groupby('nivel_experiencia')['usd'].mean().sort_values(ascending=False).index
salario_nivel = df_limpo.groupby('nivel_experiencia')['usd'].mean().reindex(ordem_nivel).reset_index()
salario_nivel.columns = ['nivel', 'salario_medio']

remoto_plotly = df_limpo['remoto'].value_counts().reset_index()
remoto_plotly.columns = ['Tipo Trabalho', 'Quantidade']

salario_por_cargo = df_limpo.groupby('cargo')['usd'].mean().nlargest(10)
top10_cargos = salario_por_cargo.reset_index()
top10_cargos.columns = ['cargo', 'salario_medio']
top10_cargos = top10_cargos.iloc[::-1].reset_index(drop=True)  # maior no topo (barras horizontais)

ds = df_limpo[df_limpo['cargo'] == 'Data Scientist']
salario_residencia = ds.groupby('residencia')['usd'].mean().sort_values(ascending=True).reset_index()
salario_residencia.columns = ['residencia', 'salario_medio']

ordem_nivel_lista = ['Junior', 'Pleno', 'Sênior', 'Estagiário']

# Figura 3x3 (mesma disposição do Matplotlib)
fig = make_subplots(
    rows=3, cols=3,
    specs=[
        [{"type": "bar"}, {"type": "bar"}, {"type": "pie"}],
        [{"type": "bar"}, {"type": "histogram"}, {"type": "box"}],
        [{"type": "box"}, {"type": "bar"}, {"type": "bar"}],
    ],
    subplot_titles=(
        'Distribuição de Senioridade',
        'Salário médio por nível de experiência',
        'Proporção do Tipo de Trabalho',
        'Top 10 cargos (maior salário médio)',
        'Distribuição de Salários Anuais',
        'BoxPlot Salário',
        'Distribuição Salarial por Nível',
        'Salário médio por residência (Data Scientist)',
        '',
    ),
    vertical_spacing=0.08,
    horizontal_spacing=0.08,
)

# (1,1) Distribuição de Senioridade
fig.add_trace(
    go.Bar(x=senioridade['nivel'], y=senioridade['quantidade'], marker=dict(color='#4ecdc4'), showlegend=False),
    row=1, col=1
)
# (1,2) Salário médio por nível
fig.add_trace(
    go.Bar(x=salario_nivel['nivel'], y=salario_nivel['salario_medio'], marker=dict(color='#45b7d1'), showlegend=False),
    row=1, col=2
)
# (1,3) Pie tipo de trabalho
fig.add_trace(
    go.Pie(
        labels=remoto_plotly['Tipo Trabalho'], values=remoto_plotly['Quantidade'],
        hole=0.35, textinfo='label+percent',
        marker=dict(colors=['#4ecdc4', '#ff6b6b', '#45b7d1']),
        textfont=dict(color='#f0f0f0', size=10), showlegend=True
    ),
    row=1, col=3
)
# (2,1) Top 10 cargos (barras horizontais)
fig.add_trace(
    go.Bar(
        x=top10_cargos['salario_medio'], y=top10_cargos['cargo'], orientation='h',
        marker=dict(color='#4ecdc4'), showlegend=False
    ),
    row=2, col=1
)
# (2,2) Histograma salários
fig.add_trace(
    go.Histogram(x=df_limpo['usd'], nbinsx=50, marker=dict(color='steelblue', line=dict(color='#2d2d2d')), showlegend=False),
    row=2, col=2
)
# (2,3) BoxPlot salário
fig.add_trace(
    go.Box(y=df_limpo['usd'], marker=dict(color='#ff6b6b'), line=dict(color='#f0f0f0'), showlegend=False),
    row=2, col=3
)
# (3,1) BoxPlot salário por nível
for i, niv in enumerate(ordem_nivel_lista):
    subset = df_limpo[df_limpo['nivel_experiencia'] == niv]['usd']
    fig.add_trace(
        go.Box(y=subset, name=niv, marker=dict(color=['#4ecdc4', '#45b7d1', '#ff6b6b', '#96ceb4'][i % 4]), showlegend=True),
        row=3, col=1
    )
# (3,2) Salário por residência (Data Scientist)
fig.add_trace(
    go.Bar(
        x=salario_residencia['salario_medio'], y=salario_residencia['residencia'], orientation='h',
        marker=dict(color='#45b7d1'), showlegend=False
    ),
    row=3, col=2
)
# (3,3) vazio — célula reservada

# Eixos e estilo escuro (mesmo do Matplotlib)
fig.update_xaxes(gridcolor='rgba(128,128,128,0.2)', zerolinecolor='#555555', tickfont=dict(color='#e0e0e0'))
fig.update_yaxes(gridcolor='rgba(128,128,128,0.2)', tickfont=dict(color='#e0e0e0'))
fig.update_layout(
    title=dict(text='Dashboard — Salários em TI (Plotly, tema escuro)', font=dict(size=16, color='white')),
    font=dict(color='#f0f0f0', size=10),
    paper_bgcolor='#1a1a1a',
    plot_bgcolor='#2d2d2d',
    legend=dict(font=dict(color='#f0f0f0'), bgcolor='#2d2d2d'),
    margin=dict(t=100, b=40, l=60, r=40),
    height=900,
)
fig.update_annotations(font=dict(size=11, color='white'))
fig.show()

