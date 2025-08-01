# src/main.py
import pandas as pd
from luhn_logic import verify_card_number

def run_pipeline():
    # --- 1. EXTRACT (Extração) ---
    print("Iniciando pipeline: Lendo dados de entrada...")
    input_path = 'data/input/card_numbers.csv'
    df = pd.read_csv(input_path)

    # --- 2. TRANSFORM (Transformação) ---
    print("Processando e validando os dados...")

    # a. Limpeza dos dados: remove hífens e espaços
    card_translation = str.maketrans({'-': '', ' ': ''})
    df['cleaned_number'] = df['card_number'].astype(str).str.translate(card_translation)

    # b. Validação (regra de negócio): aplica a lógica de Luhn
    #    O .apply() é análogo a um loop for em uma coluna
    df['is_valid'] = df['cleaned_number'].apply(verify_card_number)

    # --- 3. LOAD (Carga) ---
    print("Salvando os resultados...")
    output_path = 'data/output/validated_card_numbers.csv'
    df.to_csv(output_path, index=False)

    print(f"\nPipeline concluído com sucesso! Resultados salvos em: {output_path}")
    print("\nVisualização do resultado:")
    print(df)

if __name__ == "__main__":
    run_pipeline()