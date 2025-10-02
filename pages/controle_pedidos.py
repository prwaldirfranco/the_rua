import streamlit as st
import json
import os
from datetime import datetime

st.set_page_config(page_title="Controle de Pedidos", layout="wide")

# Verifica se está logado
if "logado" not in st.session_state or not st.session_state["logado"]:
    st.error("Você precisa estar logado para acessar esta página.")
    st.stop()

# Verifica nível de acesso
if st.session_state["nivel"] not in ["admin", "atendente"]:
    st.error("Acesso restrito.")
    st.stop()

st.title("👨‍🍳 Controle de Pedidos")

VENDAS_PATH = "data/vendas.json"

# Carregar vendas
if os.path.exists(VENDAS_PATH):
    with open(VENDAS_PATH, "r", encoding="utf-8") as f:
        vendas = json.load(f)
else:
    vendas = []

# Verifica se há novos pedidos pendentes
novos = [v for v in vendas if v.get("status") == "pendente"]

if novos:
    st.toast("📢 Novo pedido recebido!", icon="🍟")
    st.audio("https://www.soundjay.com/buttons/sounds/button-3.mp3")

# Exibir pedidos
for i, pedido in enumerate(vendas):
    if pedido.get("status") not in ["pendente", "em preparo"]:
        continue

    st.markdown(f"### Pedido #{pedido['id']} - {pedido['data']}")
    st.write(f"Status: {pedido.get('status')}")
    for item in pedido["itens"]:
        st.write(f"- {item['quantidade']}x {item['nome']}")
    st.write(f"Total: R$ {pedido['total']:.2f}")

    col1, col2 = st.columns(2)
    if pedido["status"] == "pendente":
        with col1:
            if st.button("✅ Aceitar Pedido", key=f"aceitar_{i}"):
                pedido["status"] = "em preparo"
    elif pedido["status"] == "em preparo":
        with col2:
            if st.button("🍔 Marcar como Pronto", key=f"pronto_{i}"):
                pedido["status"] = "pronto"
                pedido["pronto_em"] = datetime.now().isoformat()

    st.markdown("---")

# Salvar atualizações
with open(VENDAS_PATH, "w", encoding="utf-8") as f:
    json.dump(vendas, f, indent=4, ensure_ascii=False)
