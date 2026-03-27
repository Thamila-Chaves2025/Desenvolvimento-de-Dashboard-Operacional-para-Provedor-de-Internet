import sys
import os


sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import pandas as pd
import plotly.express as px

from modules.analise import produtividade_tecnicos
from modules.analise import detectar_baixa_produtividade

st.set_page_config(layout="wide")

st.title("Dashboard Operacional - Provedor de Internet")

clientes = pd.read_csv("data/clientes.csv")
tecnicos = pd.read_csv("data/tecnicos.csv")
ordens = pd.read_csv("data/ordens_servico.csv")

# =============================
# KPIs
# =============================

total_clientes = len(clientes)
clientes_ativos = len(clientes[clientes["status"]=="Ativo"])
chamados_abertos = len(ordens[ordens["status"]=="Aberto"])
instalacoes = len(ordens[ordens["tipo"]=="Instalação"])

col1,col2,col3,col4 = st.columns(4)

col1.metric("Clientes", total_clientes)
col2.metric("Clientes Ativos", clientes_ativos)
col3.metric("Chamados Abertos", chamados_abertos)
col4.metric("Instalações", instalacoes)

st.divider()

# =============================
# MAPA
# =============================

import folium
from streamlit_folium import st_folium

st.divider()

st.subheader("🗺 Mapa de Instalações")

# filtrar instalações

# criar coluna de GPS falso primeiro
ordens["gps_falso"] = ordens["tempo_atendimento"] == 1

# depois filtrar instalações
instalacoes_df = ordens[ordens["tipo"] == "Instalação"]
# mapa
mapa = folium.Map(location=[-14.86, -40.84], zoom_start=8)

for _, row in instalacoes_df.iterrows():


    cor = "red" if row["gps_falso"] else "blue"

    folium.Marker(
        location=[row["latitude"], row["longitude"]],
        popup=f"""
        Cliente: {row['cliente']} <br>
        Técnico: {row['tecnico']} <br>
        Cidade: {row['cidade']}
        """,
        tooltip=row["cidade"],
        icon=folium.Icon(color="blue")
    ).add_to(mapa)

# mostrar no streamlit
st_folium(mapa, width=1200, height=500)






# =============================
# RANKING DE TECNICOS
# =============================

ranking = produtividade_tecnicos(ordens)

graf_rank = px.bar(
    ranking,
    x="tecnico",
    y="atendimentos",
    title="Ranking de Produtividade dos Técnicos"
)

st.plotly_chart(graf_rank, use_container_width=True)

# =============================
# BAIXA PRODUTIVIDADE
# =============================

st.subheader("⚠ Técnicos com Baixa Produtividade")

baixa = detectar_baixa_produtividade(ordens)

st.dataframe(baixa)

# =============================
# TABELA DE ORDENS
# =============================

st.subheader("Lista de Ordens")

st.dataframe(ordens)

