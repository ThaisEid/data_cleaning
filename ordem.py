import pandas as pd
import random
from datetime import datetime, timedelta

# Funcionários e setores
funcionarios = ["Ana Souza", "Carlos Lima", "Beatriz Ramos"]
setores = ["UTI Adulto", "Centro Cirúrgico", "Neonatologia", "Radiologia", "Emergência", "Hemodiálise"]
prioridades = ["Baixa", "Média", "Alta"]
descricoes = [
    "Troca de sensor de temperatura em incubadora",
    "Manutenção preventiva em respirador",
    "Ajuste de calibração em bomba de infusão",
    "Verificação de alarmes em monitor multiparamétrico",
    "Substituição de bateria em desfibrilador",
    "Reparo em cabo de ECG",
    "Limpeza de sensor de oxigênio",
    "Configuração de equipamento novo",
    "Checagem de ventilador pulmonar",
    "Teste de segurança elétrica"
]

# Gerar dados fictícios
dados = []
codigo_base = 1000
data_inicial = datetime(2025, 7, 1)

for i in range(90):  # 3 meses de registros aproximados
    funcionario = random.choice(funcionarios)
    data_os = data_inicial + timedelta(days=random.randint(0, 90), hours=random.randint(8, 17))
    codigo = f"OS-{codigo_base + i}"
    descricao = random.choice(descricoes)
    setor = random.choice(setores)
    prioridade = random.choice(prioridades)
    status = random.choice(["Aberta", "Fechada"])
    tempo_resolucao = round(random.uniform(1.0, 5.0), 1) if status == "Fechada" else None

    dados.append([funcionario, status, data_os.strftime("%Y-%m-%d %H:%M"), codigo, descricao, setor, prioridade, tempo_resolucao])

# Criar DataFrame
colunas = ["Funcionário", "Status", "Data/Hora OS", "Cód OS", "Descrição da OS", "Setor Solicitante", "Prioridade", "Tempo de Resolução (h)"]
df = pd.DataFrame(dados, columns=colunas)

# Salvar em CSV
df.to_csv("ordens_servico_engenharia_clinica.csv", index=False, encoding="utf-8-sig")

print("✅ Planilha gerada: ordens_servico_engenharia_clinica.csv")
