# Pipeline de Validação de Dados: Uma Extensão do Projeto do Algoritmo de Luhn

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python Badge">
  <img src="https://img.shields.io/badge/Pandas-2C2D72?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas Badge">
</p>

[Read in English / Ler em Inglês](README.md)

## 📖 Sobre o Projeto

Este projeto nasceu do módulo **"Learn How to Work with Numbers and Strings by Implementing the Luhn Algorithm"**, parte do curso "Scientific Computing with Python" da freeCodeCamp.

Indo além do exercício original, tomei a iniciativa de **extrapolar o conceito para um cenário de engenharia de dados do mundo real**. Em vez de apenas uma função que valida um único número, construí um mini-pipeline de ETL que lê um lote de registros "sujos" de um arquivo CSV, os limpa, aplica a lógica de validação de Luhn e carrega os resultados enriquecidos em um novo arquivo.

Isso demonstra uma abordagem prática para resolver problemas de qualidade de dados em escala.

### ✨ Relevância para Engenharia de Dados

Este projeto demonstra habilidades fundamentais para a construção de pipelines de dados robustos:

- **Processo ETL:** Um fluxo completo de Extração, Transformação e Carga (Extract, Transform, Load) usando Python e Pandas.
- **Qualidade e Validação de Dados:** Aplicação de uma regra de negócio específica (o algoritmo de Luhn) para verificar programaticamente a integridade dos dados.
- **Limpeza de Dados:** Pré-processamento dos dados brutos para padronizar formatos antes da validação.
- **Processamento em Lote (Batch):** Manipulação de um arquivo de dados inteiro, simulando uma tarefa de processamento de dados do mundo real.

### 📋 Visão Geral do Pipeline

1.  **Extract (Extração):** Lê um arquivo CSV contendo números de cartão em vários formatos.
2.  **Transform (Transformação):** Limpa cada número (removendo espaços/hífens) e aplica o algoritmo de Luhn para verificar sua validade, criando uma nova coluna `is_valid`.
3.  **Load (Carga):** Escreve um novo arquivo CSV contendo os dados originais, os dados limpos e o resultado da validação.

### 🚀 Como Executar

1.  Clone o repositório.
2.  Crie e ative um ambiente virtual.
3.  Instale as dependências necessárias:
    ```bash
    pip install -r requirements.txt
    ```
4.  Execute o script principal para rodar o pipeline:
    ```bash
    python3 src/main.py
    ```