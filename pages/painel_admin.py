
import streamlit as st
if "logado" not in st.session_state or not st.session_state["logado"]:
    st.error("Você precisa estar logado para acessar esta página.")
    st.stop()

if st.session_state["nivel"] != "admin":
    st.error("Acesso restrito: apenas usuários com permissão de admin.")
    st.stop()


import streamlit as st
import json
import os
from datetime import datetime, date

st.set_page_config(page_title="Painel Administrativo - THE RUA", layout="wide")
st.title("📊 Painel Administrativo")

VENDAS_PATH = "data/vendas.json"
PRODUTOS_PATH = "data/produtos.json"

# Carregar vendas
if os.path.exists(VENDAS_PATH):
    with open(VENDAS_PATH, "r", encoding="utf-8") as f:
        vendas = json.load(f)
else:
    vendas = []

# Totais
total_geral = sum(v["total"] for v in vendas)
hoje = date.today()
total_hoje = sum(v["total"] for v in vendas if datetime.fromisoformat(v["data"]).date() == hoje)
pedidos_hoje = sum(1 for v in vendas if datetime.fromisoformat(v["data"]).date() == hoje)

# Carregar produtos
if os.path.exists(PRODUTOS_PATH):
    with open(PRODUTOS_PATH, "r", encoding="utf-8") as f:
        produtos = json.load(f)
else:
    produtos = []

col1, col2, col3 = st.columns(3)
col1.metric("💰 Total Geral Vendido", f"R$ {total_geral:.2f}")
col2.metric("📅 Total Vendido Hoje", f"R$ {total_hoje:.2f}")
col3.metric("🧾 Pedidos Hoje", pedidos_hoje)

st.markdown("---")
st.subheader("📦 Total de Produtos Cadastrados")
st.write(f"{len(produtos)} produtos no sistema.")

st.markdown("---")
st.subheader("🕓 Últimos Pedidos")

for v in reversed(vendas[-5:]):
    st.write(f"- 📅 {v['data']} | 💰 R$ {v['total']:.2f} | Status: `{v.get('status', 'novo')}`")
