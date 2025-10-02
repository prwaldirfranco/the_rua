
import streamlit as st
if "logado" not in st.session_state or not st.session_state["logado"]:
    st.error("Você precisa estar logado para acessar esta página.")
    st.stop()

if st.session_state["nivel"] != "admin":
    st.error("Acesso restrito: apenas usuários com permissão de admin.")
    st.stop()


import streamlit as st
import pandas as pd
import json
import os
from collections import Counter
import matplotlib.pyplot as plt

st.title("📈 Relatórios de Vendas")

VENDAS_PATH = "data/vendas.json"

if not os.path.exists(VENDAS_PATH):
    st.warning("Nenhuma venda registrada.")
    st.stop()

with open(VENDAS_PATH, "r", encoding="utf-8") as f:
    vendas = json.load(f)

if not vendas:
    st.info("Nenhuma venda registrada ainda.")
    st.stop()

# Gráfico: Vendas por Dia
st.subheader("📅 Vendas por Dia")
df = pd.DataFrame(vendas)
df["data"] = pd.to_datetime(df["data"]).dt.date
vendas_dia = df.groupby("data")["total"].sum()

fig1, ax1 = plt.subplots()
vendas_dia.plot(kind="bar", ax=ax1)
ax1.set_ylabel("Total em R$")
ax1.set_title("Vendas por Dia")
st.pyplot(fig1)

# Gráfico: Produtos Mais Vendidos
st.subheader("🍔 Produtos Mais Vendidos")
contador = Counter()
for v in vendas:
    for item in v["itens"]:
        contador[item["nome"]] += item["quantidade"]

nomes = list(contador.keys())
quantidades = list(contador.values())

fig2, ax2 = plt.subplots()
ax2.pie(quantidades, labels=nomes, autopct="%1.1f%%", startangle=140)
ax2.axis("equal")
st.pyplot(fig2)
