import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "data", "dados_pacientes.csv")
OUTPUT_PATH = os.path.join(BASE_DIR, "..", "output", "pacientes_com_regras_dq.csv")

print("=== CARREGANDO DADOS ===")
df = pd.read_csv(DATA_PATH)

# ===============================
# REGRA 1 — ID PACIENTE
# ===============================
df["dq_id_unico"] = ~df["id_paciente"].duplicated()
df["dq_id_nulo"] = df["id_paciente"].notnull()

# ===============================
# REGRA 2 — IDADE
# ===============================
df["dq_idade_valida"] = df["idade(anos)"].between(0, 120)

# ===============================
# REGRA 3 — ALTURA
# ===============================
df["dq_altura_valida"] = df["altura(cm)"].between(100, 230)

# ===============================
# REGRA 4 — PESO
# ===============================
df["dq_peso_valido"] = df["peso(kg)"].between(30, 300)

# ===============================
# REGRA 5 — TIPO SANGUÍNEO
# ===============================
tipos_sanguineos_validos = {
    "A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"
}
df["dq_tipo_sanguineo_valido"] = df["tipo_sanguineo"].isin(tipos_sanguineos_validos)

# ===============================
# REGRA 6 — ESTADO CIVIL
# ===============================
estados_civis_validos = {
    "Solteiro", "Casado", "Divorciado", "Viúvo"
}
df["dq_estado_civil_valido"] = df["estado_civil"].isin(estados_civis_validos)

# ===============================
# SCORE GERAL DE QUALIDADE
# ===============================
dq_columns = [
    "dq_id_unico",
    "dq_id_nulo",
    "dq_idade_valida",
    "dq_altura_valida",
    "dq_peso_valido",
    "dq_tipo_sanguineo_valido",
    "dq_estado_civil_valido"
]

df["dq_score"] = df[dq_columns].mean(axis=1)

# ===============================
# STATUS FINAL
# ===============================
df["dq_status"] = df["dq_score"].apply(
    lambda x: "OK" if x == 1 else "ERRO"
)

# ===============================
# OUTPUT
# ===============================
print("\n=== AMOSTRA COM REGRAS DE QUALIDADE ===")
print(df.head(10))

df.to_csv(OUTPUT_PATH, index=False)

print("\nArquivo gerado em /output/pacientes_com_regras_dq.csv")
