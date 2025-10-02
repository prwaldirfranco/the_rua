
import streamlit as st
from datetime import datetime

if "logado" not in st.session_state or not st.session_state["logado"]:
    st.error("Você precisa estar logado para acessar esta página.")
    st.stop()

if st.session_state["nivel"] not in ["admin", "atendente"]:
    st.error("Acesso restrito: apenas usuários com permissão de atendimento.")
    st.stop()


import streamlit as st
import json
import os

st.set_page_config(page_title="Painel Entregador - THE RUA", layout="wide")
st.title("🚚 Painel do Entregador")

VENDAS_PATH = "data/vendas.json"

if os.path.exists(VENDAS_PATH):
    with open(VENDAS_PATH, "r", encoding="utf-8") as f:
        vendas = json.load(f)
else:
    vendas = []

# Filtrar pedidos prontos para entrega
prontos = [v for v in vendas if v.get("status") == "pronto"]

if not prontos:
    st.info("Nenhum pedido pronto para entrega no momento.")
else:
    for i, v in enumerate(prontos):
        with st.container():
            st.markdown(f"### 🧾 Pedido #{i+1} - {v['data']}")
            st.write(f"**Total:** R$ {v['total']:.2f}")
            if v.get("entrega"):
                st.write(f"📍 **Endereço:** {v.get('endereco')}")
                st.write(f"📞 **Contato:** {v.get('contato')}")
                st.write(f"📝 **Referência:** {v.get('referencia')}")
            for item in v['itens']:
                st.write(f"- {item['quantidade']}x {item['nome']}")

            if st.button("✅ Pedido Entregue", key=f"entregue_{i}"):
                v["status"] = "entregue"
                v["entregue_em"] = datetime.now().isoformat()

            st.markdown("---")

# Salvar atualizações
with open(VENDAS_PATH, "w", encoding="utf-8") as f:
    json.dump(vendas, f, indent=4, ensure_ascii=False)
