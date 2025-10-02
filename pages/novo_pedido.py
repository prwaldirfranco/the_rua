
import streamlit as st
if "logado" not in st.session_state or not st.session_state["logado"]:
    st.error("Você precisa estar logado para acessar esta página.")
    st.stop()

if st.session_state["nivel"] not in ["admin", "atendente"]:
    st.error("Acesso restrito: apenas usuários com permissão de atendimento.")
    st.stop()

import streamlit as st
import json
import os
from datetime import datetime
import uuid

st.set_page_config(page_title="Novo Pedido - THE RUA", layout="wide")
st.title("🛒 Novo Pedido")

CARDAPIO_PATH = "data/cardapio.json"
VENDAS_PATH = "data/vendas.json"

# Carregar cardápio
if os.path.exists(CARDAPIO_PATH):
    with open(CARDAPIO_PATH, "r", encoding="utf-8") as f:
        cardapio = json.load(f)
else:
    cardapio = []

# Criar pedido
pedido = []
st.subheader("🍔 Escolha os Itens")

for item in cardapio:
    col1, col2 = st.columns([4, 1])
    with col1:
        st.markdown(f"**{item['nome']}** — R$ {item['preco']:.2f}")
    with col2:
        qtd = st.number_input(f"Qtd {item['nome']}", min_value=0, step=1, key=item['id'])
        if qtd > 0:
            pedido.append({
                "nome": item["nome"],
                "quantidade": qtd,
                "preco": item["preco"]
            })

if not pedido:
    st.warning("Selecione pelo menos 1 item.")
    st.stop()

st.subheader("📍 Entrega ou Retirada")
entrega = st.radio("Tipo de pedido:", ["Entrega", "Retirada"]) == "Entrega"

endereco = contato = referencia = ""
if entrega:
    endereco = st.text_input("Endereço")
    contato = st.text_input("Telefone/WhatsApp")
    referencia = st.text_input("Ponto de Referência")

# Novo: forma de pagamento
st.subheader("💳 Pagamento")
forma_pagamento = st.selectbox("Forma de Pagamento", ["Cartão", "Pix", "Dinheiro"])

troco_para = None
if forma_pagamento == "Dinheiro":
    precisa_troco = st.radio("Precisa de troco?", ["Não", "Sim"])
    if precisa_troco == "Sim":
        troco_para = st.number_input("Troco para quanto?", min_value=0.0, step=1.0)

if st.button("✅ Finalizar Pedido"):
    total = sum(item["quantidade"] * item["preco"] for item in pedido)
    pedido_final = {
        "id": str(uuid.uuid4()),
        "data": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "itens": pedido,
        "total": total,
        "entrega": entrega,
        "endereco": endereco,
        "contato": contato,
        "referencia": referencia,
        "forma_pagamento": forma_pagamento,
        "troco_para": troco_para if forma_pagamento == "Dinheiro" else None,
        "status": "pendente"
    }

    if os.path.exists(VENDAS_PATH):
        with open(VENDAS_PATH, "r", encoding="utf-8") as f:
            vendas = json.load(f)
    else:
        vendas = []

    vendas.append(pedido_final)
    with open(VENDAS_PATH, "w", encoding="utf-8") as f:
        json.dump(vendas, f, indent=4, ensure_ascii=False)

    st.success("Pedido realizado com sucesso!")
