import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

INPUT_PATH = os.path.join(BASE_DIR, "..", "output", "pacientes_com_regras_dq.csv")
OUTPUT_AUDIT = os.path.join(BASE_DIR, "..", "output", "pacientes_com_imc_audit.csv")
OUTPUT_BI = os.path.join(BASE_DIR, "..", "output", "pacientes_curados_bi.csv")

print("=== CARREGANDO DADOS COM REGRAS DE QUALIDADE ===")
df = pd.read_csv(INPUT_PATH)

# ===============================
# CÁLCULO DO IMC
# ===============================
print("=== CALCULANDO IMC ===")

df["altura_m"] = (df["altura(cm)"] / 100).astype("float64")

df["imc"] = (
    df["peso(kg)"].astype("float64") /
    (df["altura_m"] ** 2)
).round(2)

# ===============================
# REGRA DE QUALIDADE — IMC
# ===============================
IMC_MIN = 16
IMC_MAX = 40

df["dq_imc_valido"] = df["imc"].between(IMC_MIN, IMC_MAX)

# ===============================
# ATUALIZA SCORE DE QUALIDADE
# ===============================
dq_columns = [
    "dq_id_unico",
    "dq_id_nulo",
    "dq_idade_valida",
    "dq_altura_valida",
    "dq_peso_valido",
    "dq_tipo_sanguineo_valido",
    "dq_estado_civil_valido",
    "dq_imc_valido"
]

df["dq_score_final"] = df[dq_columns].mean(axis=1)

df["dq_status_final"] = df["dq_score_final"].apply(
    lambda x: "OK" if x == 1 else "ERRO"
)

# ===============================
# DATASET CURADO PARA BI
# ===============================
df_bi = df[df["dq_status_final"] == "OK"].copy()

# ===============================
# OUTPUTS
# ===============================
os.makedirs("../output", exist_ok=True)

df.to_csv(OUTPUT_AUDIT, index=False)
df_bi.to_csv(OUTPUT_BI, index=False)

print("\n=== RESUMO ===")
print(f"Total de registros: {len(df)}")
print(f"Registros válidos para BI: {len(df_bi)}")
print(f"Registros excluídos por qualidade: {len(df) - len(df_bi)}")

print("\nArquivos gerados:")
print("- /output/pacientes_com_imc_audit.csv (auditoria)")
print("- /output/pacientes_curados_bi.csv (Power BI)")
