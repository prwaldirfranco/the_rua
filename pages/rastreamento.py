import streamlit as st
import json
import os

st.set_page_config(page_title="Rastreamento de Pedido - THE RUA", layout="centered")
st.title("📦 Rastreamento de Pedido")

VENDAS_PATH = "data/vendas.json"

# Obter ID da URL ou do input
query_params = st.query_params
pedido_id = query_params.get("id", [None])[0]

if not pedido_id:
    pedido_id = st.text_input("Digite o número do pedido:")

if pedido_id:
    if os.path.exists(VENDAS_PATH):
        with open(VENDAS_PATH, "r", encoding="utf-8") as f:
            vendas = json.load(f)
    else:
        vendas = []

    pedido = next((v for v in vendas if v.get("id") == pedido_id), None)

    if pedido:
        st.subheader(f"🧾 Pedido #{pedido_id}")
        st.write(f"📅 Data: {pedido['data']}")
        st.write("### 🧺 Itens:")
        for item in pedido["itens"]:
            st.write(f"- {item['quantidade']}x {item['nome']}")

        st.write(f"💰 Total: R$ {pedido['total']:.2f}")
        if pedido.get("entrega"):
            st.write(f"📍 Endereço: {pedido.get('endereco')}")
            st.write(f"📞 Contato: {pedido.get('contato')}")
            st.write(f"📌 Referência: {pedido.get('referencia')}")

        status = pedido.get("status", "pendente")

        status_map = {
            "pendente": "🟡 Pendente",
            "em preparo": "🔧 Em Preparo",
            "pronto": "🍔 Pronto",
            "entregando": "🚚 Saiu para entrega",
            "entregue": "✅ Entregue"
        }

        st.write("### 📍 Status atual:")
        st.markdown(f"## {status_map.get(status, '🟡 Pendente')}")
    else:
        st.warning("Pedido não encontrado.")
