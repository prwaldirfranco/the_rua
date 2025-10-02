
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
from io import StringIO

VENDAS_PATH = "data/vendas.json"

st.title("📤 Exportar Vendas")

if os.path.exists(VENDAS_PATH):
    with open(VENDAS_PATH, "r", encoding="utf-8") as f:
        vendas = json.load(f)

    dados = []
    for venda in vendas:
        for item in venda["itens"]:
            dados.append({
                "Data": venda["data"],
                "Produto": item["nome"],
                "Quantidade": item["quantidade"],
                "Preço Unitário": item["preco"],
                "Subtotal": item["quantidade"] * item["preco"],
                "Entrega": "Sim" if venda.get("entrega") else "Não",
                "Endereço": venda.get("endereco", ""),
                "Contato": venda.get("contato", ""),
                "Referência": venda.get("referencia", ""),
                "Total Pedido": venda["total"]
            })

    df = pd.DataFrame(dados)
    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "📥 Baixar Vendas em CSV",
        data=csv,
        file_name="vendas_the_rua.csv",
        mime="text/csv"
    )

    st.dataframe(df)
else:
    st.warning("Nenhuma venda registrada ainda.")
