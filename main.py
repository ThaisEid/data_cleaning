import pandas as pd

tabela = pd.read_csv('ordens_servico_engenharia_clinica.csv')
tabela.columns = ['Funcionário', 'Status', 'Data/Hora OS', 'Cód OS', 'Descrição da OS', 'Setor Solicitante', 'Prioridade', 'Tempo de Resolução (h)']
tabela.columns = tabela.columns.str.strip().str.lower()
tabela = tabela.drop_duplicates()
tabela = tabela.dropna(axis =1, how='all')
tabela = tabela.dropna(axis =0, how='all')
tabela['cód os'] = pd.to_numeric(tabela['cód os'].str.replace('OS-', ''), errors='coerce')
tabela['tempo de resolução (h)'] = tabela['tempo de resolução (h)'].fillna(tabela['tempo de resolução (h)'].mean())
tabela['data/hora os'] = pd.to_datetime(tabela['data/hora os'], format='%Y-%m-%d %H:%M', errors='coerce')

                      
print(tabela)
