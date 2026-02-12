{{ config(materialized='table') }}

SELECT
    -- 1. Padronização: Tudo maiúsculo para corrigir "Matriz", "matriz", "FILIAL"
    UPPER(loja) as nome_loja,
    
    -- 2. Tratamento de Nulos: Se o cliente vier vazio, coloca "NAO INFORMADO"
    COALESCE(cliente, 'NAO INFORMADO') as nome_cliente,
    
    -- 3. Tratamento de Valores: Se vier nulo, assume 0 (para não quebrar soma)
    COALESCE(valor, 0) as valor_venda,
    
    -- 4. Tipagem: Garante que a data é data mesmo
    SAFE_CAST(data as DATE) as data_venda,
    
    -- 5. Auditoria: Data de hoje para saber quando processou
    CURRENT_TIMESTAMP() as data_processamento

FROM
    `lab-engenharia-dados.vendas_raw.tb_vendas_bruta`