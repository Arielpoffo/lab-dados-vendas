from google.cloud import bigquery

# --- CONFIGURAÇÕES ---
PROJETO_ID = "lab-engenharia-dados"
DATASET_NAME = "vendas_raw"    # Nome do banco de dados
TABLE_NAME = "tb_vendas_bruta" # Nome da tabela

# ATENÇÃO: Estou usando o bucket exato que você criou no passo anterior
URI_ARQUIVO = "gs://datalake-ariel-poffo-vendas-2026-02/raw/2026/vendas_hoje.csv" 

def carregar_bigquery():
    # O Python usa sua autenticação automática
    client = bigquery.Client(project=PROJETO_ID)

    # 1. Cria o Dataset (se não existir)
    dataset_id = f"{PROJETO_ID}.{DATASET_NAME}"
    try:
        client.get_dataset(dataset_id)
        print(f"> Dataset {DATASET_NAME} já existe.")
    except:
        client.create_dataset(dataset_id)
        print(f"> Dataset {DATASET_NAME} criado com sucesso.")

    # 2. Configura a carga (CSV -> Tabela)
    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.CSV,
        skip_leading_rows=1, # Pula o cabeçalho
        autodetect=True,     # Tenta adivinhar se é número ou texto
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE # Apaga e escreve de novo
    )

    # 3. Executa a carga
    table_id = f"{dataset_id}.{TABLE_NAME}"
    print(f"> Carregando dados do Storage para a tabela {TABLE_NAME}...")
    
    load_job = client.load_table_from_uri(URI_ARQUIVO, table_id, job_config=job_config)
    load_job.result()  # Espera terminar a carga

    # 4. Confirmação
    tabela = client.get_table(table_id)
    print(f"> SUCESSO! {tabela.num_rows} linhas carregadas no BigQuery.")

if __name__ == "__main__":
    carregar_bigquery()