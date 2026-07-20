# 🩺 Data Quality Pipeline para Business Intelligence

<p align="center">
  <img
    src="https://github.com/user-attachments/assets/4bdf65ba-d3fb-4c1a-830c-83546fe1ebba"
    width="650"
    alt="Dashboard Power BI"
  />
</p>

<p align="center">
  <em>Dashboard desenvolvido a partir do dataset tratado pelo pipeline de Data Quality.</em>
</p>

Pipeline de preparação e qualidade de dados desenvolvido em **Python** utilizando **Pandas**, com foco na validação, tratamento e enriquecimento de dados de pacientes para consumo em **Power BI**.

Este projeto foi desenvolvido com o objetivo de aprimorar conhecimentos em **Python**, **Data Quality**, **Análise de Dados** e **Business Intelligence**, simulando um fluxo de preparação de dados semelhante ao utilizado em ambientes corporativos.

---

# 🎯 Objetivo

Construir um pipeline capaz de transformar uma base de dados bruta em um dataset confiável para análises e dashboards, aplicando regras de qualidade, cálculo de indicadores e geração de arquivos para auditoria.

---

# 💼 Valor para o negócio

Em projetos de Business Intelligence, a qualidade dos dados é fundamental para garantir análises confiáveis e apoiar a tomada de decisão.

Este pipeline demonstra um processo semelhante ao utilizado por equipes de Dados e BI para validar informações antes da construção de dashboards e indicadores gerenciais.

## Benefícios para uma empresa

- Automatização da validação de dados;
- Padronização das regras de qualidade;
- Identificação de inconsistências;
- Geração de datasets auditáveis;
- Base pronta para consumo em Power BI;
- Redução de erros em análises e indicadores.

---

# 🚀 Tecnologias utilizadas

- Python
- Pandas
- Power BI
- CSV
- ETL
- Data Quality
- Business Intelligence

---

# 🏗 Arquitetura do Pipeline

```text
                Dados Brutos (CSV)
                        │
                        ▼
        Profiling e Diagnóstico Inicial
                        │
                        ▼
      Aplicação das Regras de Data Quality
                        │
                        ▼
          Cálculo do Índice de Massa Corporal
                        │
                        ▼
      Auditoria e Classificação dos Registros
                        │
                        ▼
         Dataset Curado para Power BI
                        │
                        ▼
            Dashboard Analítico
```

---

# 📁 Estrutura do projeto

```text
data-quality-pacientes/

├── data/
│   └── dados_pacientes.csv
│
├── scripts/
│   ├── 01_load_and_profile.py
│   ├── 02_data_quality_rules.py
│   └── 03_imc_and_filter.py
│
├── output/
│   ├── pacientes_com_regras_dq.csv
│   ├── pacientes_com_imc_audit.csv
│   └── pacientes_curados_bi.csv
│
└── README.md
```

---

# 🔄 Etapas do Pipeline

## 1. Profiling dos dados

O primeiro script realiza um diagnóstico completo da base de pacientes, identificando:

- Quantidade de registros;
- Tipos de dados;
- Valores nulos;
- Registros duplicados;
- Estatísticas descritivas;
- Distribuição das variáveis.

---

## 2. Regras de Data Quality

São aplicadas regras para validar:

- ID único;
- ID não nulo;
- Idade válida;
- Altura válida;
- Peso válido;
- Tipo sanguíneo válido;
- Estado civil válido.

Ao final desta etapa é calculado um **Data Quality Score**, classificando cada registro como **OK** ou **ERRO**.

---

## 3. Cálculo do IMC

Após a validação inicial são realizadas:

- Conversão da altura para metros;
- Cálculo do IMC;
- Validação do IMC;
- Atualização do Data Quality Score;
- Classificação final da qualidade dos dados.

---

## 4. Geração dos datasets

O pipeline gera automaticamente três arquivos:

| Arquivo | Finalidade |
|----------|------------|
| pacientes_com_regras_dq.csv | Base após aplicação das regras |
| pacientes_com_imc_audit.csv | Base completa para auditoria |
| pacientes_curados_bi.csv | Dataset limpo para utilização no Power BI |

---

# 📋 Regras de Qualidade

| Regra | Critério |
|--------|----------|
| ID | Obrigatório e único |
| Idade | Entre 0 e 120 anos |
| Altura | Entre 100 e 230 cm |
| Peso | Entre 30 e 300 kg |
| Tipo sanguíneo | Valores válidos |
| Estado civil | Valores válidos |
| IMC | Entre 16 e 40 |

---

# 📊 Dashboard desenvolvido no Power BI

Após o tratamento dos dados, foi desenvolvido um dashboard analítico no Power BI para explorar indicadores demográficos e de saúde da base de pacientes.

O painel permite visualizar rapidamente o perfil da população analisada e demonstra como uma base tratada pode ser utilizada para geração de informações gerenciais. Os principais indicadores exibidos incluem total de pacientes, idade média, IMC médio, altura média, peso médio, distribuição por faixa etária, categoria de IMC, estado civil e tipo sanguíneo.

> **Sugestão:** adicione uma captura do dashboard nesta seção.

```text
images/
└── dashboard-imc.png
```

```markdown
![Dashboard Power BI](images/dashboard-imc.png)
```

---

# 📈 Resultados

O pipeline gera uma base pronta para utilização em projetos de Business Intelligence contendo:

- Indicadores de qualidade por registro;
- Data Quality Score;
- IMC calculado;
- Status final da qualidade dos dados;
- Dataset filtrado para análise.

O dashboard gerado apresenta, entre outros indicadores:

| Indicador | Valor |
|-----------|------:|
| Total de pacientes | **672** |
| Idade média | **55,67 anos** |
| IMC médio | **27,85** |
| Altura média | **1,82 m** |
| Peso médio | **92,99 kg** |

Os valores acima foram obtidos a partir do dashboard desenvolvido no Power BI.

---

# ▶ Como executar

Clone o repositório:

```bash
git clone https://github.com/silaspmart/data-quality-pacientes.git
```

Instale as dependências:

```bash
pip install pandas
```

Execute os scripts na seguinte ordem:

```bash
python scripts/01_load_and_profile.py

python scripts/02_data_quality_rules.py

python scripts/03_imc_and_filter.py
```

---

# 🧠 Competências demonstradas

- Python
- Pandas
- ETL
- Data Profiling
- Data Quality
- Limpeza de Dados
- Preparação de Dados
- Business Intelligence
- Power BI
- Visualização de Dados
- Manipulação de arquivos CSV

---

# 🔄 Versionamento

## Versão 1.0

- Pipeline completo de preparação de dados;
- Profiling da base;
- Regras de Data Quality;
- Cálculo do IMC;
- Data Quality Score;
- Dataset para auditoria;
- Dataset curado para Power BI;
- Dashboard analítico.

---

# 💡 Melhorias futuras

- Integração com PostgreSQL;
- Automatização do pipeline com Apache Airflow;
- Testes automatizados das regras de qualidade;
- Dashboard com atualização automática;
- Containerização com Docker;
- Pipeline de CI/CD.

---

# 👨‍💻 Autor

**Silas Pereira Martins**

Graduado em Engenharia de Produção, estudante do Curso Técnico em Desenvolvimento de Sistemas e apaixonado por Análise de Dados, Business Intelligence e Desenvolvimento Back-end.

- GitHub: https://github.com/silaspmart
- LinkedIn: https://www.linkedin.com/in/silas-martins-97b69194/
````
