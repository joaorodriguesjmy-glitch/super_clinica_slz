import json
import os
import sqlite3
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Super Clínica São Luís (MA) - Painel Gestor", layout="wide")

st.title("🏥 Super Clínica São Luís (MA) — Painel Executivo de Atendimento")
st.caption("Dashboard web complementar ao Jupyter Notebook (JSON + SQLite)")

ARQUIVO_DADOS = "super_clinica_slz.json"
BANCO_SQLITE = "super_clinica_slz.db"

def carregar_dataframe():
    if os.path.exists(BANCO_SQLITE):
        conn = sqlite3.connect(BANCO_SQLITE)
        df_db = pd.read_sql_query("SELECT * FROM pacientes", conn)
        conn.close()
        if not df_db.empty:
            return df_db
    if os.path.exists(ARQUIVO_DADOS):
        with open(ARQUIVO_DADOS, "r", encoding="utf-8") as f:
            return pd.DataFrame(json.load(f))
    return pd.DataFrame([
        {"nome": "Maria José Cutrim", "cpf": "123.456.789-00", "idade": 42, "telefone": "(98) 98812-3456",
         "bairro": "Cohama", "unidade": "Super Clínica - Cohama", "especialidade": "Cardiologia", "convenio": "SUS / Cartão Nacional"},
        {"nome": "Carlos Eduardo Lindoso", "cpf": "234.567.890-11", "idade": 28, "telefone": "(98) 99123-4567",
         "bairro": "Renascença", "unidade": "Super Clínica - Centro", "especialidade": "Ortopedia", "convenio": "Particular"},
        {"nome": "Raimunda Nonata Sousa", "cpf": "345.678.901-22", "idade": 67, "telefone": "(98) 98456-7890",
         "bairro": "Cidade Operária", "unidade": "Super Clínica - Cohama", "especialidade": "Clínica Médica", "convenio": "Plano Saúde MA"},
    ])

df = carregar_dataframe()

# Filtros laterais
st.sidebar.header("Filtros — Unidades SLZ")
unidades = ["Todas"] + sorted(df["unidade"].unique().tolist())
unidade_sel = st.sidebar.selectbox("Unidade Super Clínica:", unidades)

if unidade_sel != "Todas":
    df = df[df["unidade"] == unidade_sel]

# Indicadores principais
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total de Pacientes", len(df))
col2.metric("Média de Idade", f"{df['idade'].mean():.1f} anos" if not df.empty else "0")
col3.metric("Bairros Atendidos", df["bairro"].nunique() if not df.empty else 0)
col4.metric("Especialidades", df["especialidade"].nunique() if not df.empty else 0)

st.divider()

c1, c2 = st.columns(2)
with c1:
    st.subheader("Demanda por Bairro de São Luís - MA")
    st.bar_chart(df["bairro"].value_counts())

with c2:
    st.subheader("Demanda por Especialidade")
    st.bar_chart(df["especialidade"].value_counts())

st.subheader("Base Cadastral de Pacientes")
st.dataframe(df, use_container_width=True)
