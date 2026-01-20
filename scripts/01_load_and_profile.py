import os
import pandas as pd

# Caminhos
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "data", "dados_pacientes.csv")


def main():
    print("=== CARREGANDO DADOS ===")
    df = pd.read_csv(DATA_PATH)

    print("\n=== VISÃO GERAL ===")
    print(df.head(10))

    print("\n=== DIMENSÃO DO DATASET ===")
    print(f"Linhas: {df.shape[0]}")
    print(f"Colunas: {df.shape[1]}")

    print("\n=== TIPOS DE DADOS ===")
    print(df.dtypes)

    print("\n=== VALORES NULOS (ABSOLUTO) ===")
    print(df.isnull().sum())

    print("\n=== VALORES NULOS (%) ===")
    print((df.isnull().mean() * 100).round(2))

    print("\n=== LINHAS DUPLICADAS ===")
    print(df.duplicated().sum())

    print("\n=== ESTATÍSTICAS BÁSICAS (NUMÉRICOS) ===")
    print(df.describe())

    print("\n=== ESTATÍSTICAS BÁSICAS (CATEGÓRICOS) ===")
    print(df.describe(include="object"))

if __name__ == "__main__":
    main()
