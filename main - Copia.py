import pandas as pd

# Criar DataFrame com dados de teste
dados = {
    "codigo_produto": ["P001","P001","P001","P002","P002","P002","P003","P003","P003","P003"],
    "nome_produto": ["Produto A","Produto A","Produto A","Produto B","Produto B","Produto B","Produto C","Produto C","Produto C","Produto C"],
    "codigo_subproduto": ["SP001","SP001","SP002","SP003","SP003","SP004","SP005","SP005","SP006","SP006"],
    "subproduto": ["Sub A1","Sub A1","Sub A2","Sub B1","Sub B1","Sub B2","Sub C1","Sub C1","Sub C2","Sub C2"],
    "materia_prima": ["MP1","MP1","MP2","MP3","MP3","MP4","MP5","MP5","MP6","MP6"],
    "operacao": ["Corte","Solda","Montagem","Corte","Pintura","Montagem","Corte","Solda","Montagem","Pintura"],
    "maquina": ["M1","M2","M3","M1","M4","M3","M2","M2","M3","M4"],
    "operadores": [2,1,3,2,1,2,1,2,3,1],
    "tempo_segundos": [600,900,1200,800,1000,1500,500,700,1100,900]
}

df_teste = pd.DataFrame(dados)

# Salvar Excel
df_teste.to_excel("planilha_teste.xlsx", index=False)

print("Planilha 'planilha_teste.xlsx' criada com sucesso!")
