import pandas as pd

df = pd.read_csv('Membros.csv')

df['Nivel_Senioridade'] = df['Nivel_Senioridade'].astype(str).str.lower().str.strip()
df['Nivel_Senioridade'] = df['Nivel_Senioridade'].replace({
    'jr': 'Júnior',
    'júnior': 'Júnior',
    'junior': 'Júnior',
    'p': 'Pleno',
    'pleno': 'Pleno',
    'sênior': 'Sênior',
    'senior': 'Sênior',
    'n/d': None,
    'nan': None
})
moda = df['Nivel_Senioridade'].mode()[0]
df['Nivel_Senioridade'] = df['Nivel_Senioridade'].fillna(moda)

df['Avaliacao_Tecnica'] = pd.to_numeric(df['Avaliacao_Tecnica'].astype(str).str.replace(',', '.'), errors='coerce')
df['Avaliacao_Comportamental'] = pd.to_numeric(df['Avaliacao_Comportamental'].astype(str).str.replace(',', '.'), errors='coerce')
df['Avaliacao_Tecnica'] = df['Avaliacao_Tecnica'].fillna(df['Avaliacao_Tecnica'].mean())
df['Avaliacao_Comportamental'] = df['Avaliacao_Comportamental'].fillna(df['Avaliacao_Comportamental'].mean())

df['Engajamento_PIGs'] = df['Engajamento_PIGs'].astype(str).str.replace('%', '').str.strip()
df['Engajamento_PIGs'] = pd.to_numeric(df['Engajamento_PIGs'], errors='coerce') / 100
df['Engajamento_PIGs'] = df['Engajamento_PIGs'].fillna(df['Engajamento_PIGs'].mean())

df['Score_Desempenho'] = (df['Avaliacao_Tecnica'] * 0.5) + (df['Avaliacao_Comportamental'] * 0.5)

df['Status_Membro'] = df.apply(
    lambda x: 'Em Destaque' if x['Score_Desempenho'] >= 7.0 and x['Engajamento_PIGs'] >= 0.8 else 'Padrão',
    axis=1
)

df['Avaliacao_Tecnica'] = df['Avaliacao_Tecnica'].round(2)
df['Avaliacao_Comportamental'] = df['Avaliacao_Comportamental'].round(2)
df['Engajamento_PIGs'] = df['Engajamento_PIGs'].round(2)
df['Score_Desempenho'] = df['Score_Desempenho'].round(2)

df['id_membro'] = df['id_membro'].astype(str)
df.to_csv('Base_Membros_Tratada.csv', index=False, float_format='%.2f')
