import pandas as pd
from google.cloud import storage
from datetime import datetime
import os

# --- CONFIGURAÇÕES ---
PROJETO_ID = "lab-engenharia-dados"
# Mude o nome do bucket para um único (ex: adicione data de hoje)
NOME_BUCKET = "datalake-ariel-poffo-vendas-2026-02" 
NOME_ARQUIVO = "vendas_hoje.csv"

print("--- 1. INICIANDO INGESTÃO ---")

# A. Gerando dados falsos (Simulando o sistema da empresa)
dados = [
    {"id": 100, "data": "2026-02-10", "cliente": "JOAO SILVA", "valor": 150.00, "loja": "Matriz"},
    {"id": 101, "data": "2026-02-10", "cliente": "Maria Souza", "valor": 300.50, "loja": "Filial 1"},
    {"id": 102, "data": "2026-02-11", "cliente": "Jose Santos", "valor": None, "loja": "matriz"}, 
    {"id": 103, "data": "2026-02-11", "cliente": "Ana Lima", "valor": 50.00, "loja": "FILIAL 1"}
]
df = pd.DataFrame(dados)

# Salva o CSV na pasta D:\Projetos\LabDados
df.to_csv(NOME_ARQUIVO, index=False)
print(f"> Arquivo CSV gerado localmente: {NOME_ARQUIVO}")

# B. Upload para o Google Cloud Storage
def upload_para_gcp():
    # O Python pega sua autenticação do gcloud sozinho
    client = storage.Client(project=PROJETO_ID)
    
    # Verifica/Cria o bucket
    try:
        bucket = client.get_bucket(NOME_BUCKET)
        print(f"> Bucket {NOME_BUCKET} encontrado.")
    except:
        print(f"> Bucket {NOME_BUCKET} não existe. Criando...")
        bucket = client.create_bucket(NOME_BUCKET, location="US")

    # Caminho na nuvem: raw / ano / arquivo
    caminho_nuvem = f"raw/{datetime.now().year}/{NOME_ARQUIVO}"
    
    blob = bucket.blob(caminho_nuvem)
    blob.upload_from_filename(NOME_ARQUIVO)
    
    print(f"> SUCESSO! Arquivo enviado para: gs://{NOME_BUCKET}/{caminho_nuvem}")

if __name__ == "__main__":
    upload_para_gcp()