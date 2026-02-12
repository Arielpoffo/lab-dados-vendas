import pandas as pd
from google.cloud import storage
import os

# --- CONFIGURAÇÕES ---
# 1. Autenticação: 
# NÃO precisamos mais da linha 'os.environ'. 
# O Python vai pegar a autenticação automática do seu Windows (que você acabou de criar).

# 2. Nome do Bucket (Já coloquei o correto que você achou no terminal)
NOME_BUCKET = "datalake-ariel-poffo-vendas-2026-02"

def processar_comissoes():
    print(f"--- INICIANDO PROCESSAMENTO ---")
    
    # 1. CRIAR DADOS
    print("1. Gerando dados de vendas na memória...")
    dados = {
        'id_venda': [101, 102, 103, 104, 105],
        'vendedor': ['Ana', 'Bruno', 'Carlos', 'Ana', 'Bruno'],
        'loja': ['MATRIZ', 'FILIAL 1', 'MATRIZ', 'FILIAL 1', 'MATRIZ'],
        'valor_venda': [1000.00, 500.00, 1200.50, 3000.00, 450.00],
        'data': ['2026-02-12', '2026-02-12', '2026-02-12', '2026-02-12', '2026-02-12']
    }
    df = pd.DataFrame(dados)
    
    print("\n[DADOS BRUTOS]:")
    print(df)

    # 2. TRANSFORMAÇÃO
    print("\n2. Calculando regras de negócio...")
    df['valor_comissao'] = df['valor_venda'] * 0.10
    df_filtrado = df[df['valor_venda'] > 600]

    print("\n[RELATÓRIO FINAL - Vendas > 600]:")
    print(df_filtrado)

    # 3. EXPORTAÇÃO LOCAL
    print("\n3. Salvando arquivo CSV localmente...")
    nome_arquivo = "relatorio_comissoes_fev2026.csv"
    df_filtrado.to_csv(nome_arquivo, index=False, sep=';') 
    print(f"   > Arquivo salvo: {nome_arquivo}")

    # 4. UPLOAD PARA A NUVEM
    print("\n4. Enviando para o Google Cloud Storage...")
    
    try:
        # O Python procura a credencial sozinho agora!
        client = storage.Client()
        bucket = client.bucket(NOME_BUCKET)
        
        blob = bucket.blob(f'relatorios/{nome_arquivo}')
        blob.upload_from_filename(nome_arquivo)

        print(f"   SUCESSO! 🚀")
        print(f"   Arquivo disponível em: gs://{NOME_BUCKET}/relatorios/{nome_arquivo}")
        
    except Exception as e:
        print("\n❌ ERRO NO UPLOAD:")
        print(f"Erro detalhado: {e}")

if __name__ == "__main__":
    processar_comissoes()