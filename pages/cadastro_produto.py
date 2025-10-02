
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
from PIL import Image

PRODUTOS_PATH = "data/produtos.json"
IMAGEM_DIR = "assets/produtos"

st.title("📦 Cadastro de Produtos")

def carregar_produtos():
    if os.path.exists(PRODUTOS_PATH):
        with open(PRODUTOS_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salvar_produtos(produtos):
    with open(PRODUTOS_PATH, "w", encoding="utf-8") as f:
        json.dump(produtos, f, indent=4, ensure_ascii=False)

produtos = carregar_produtos()

with st.form("form_produto"):
    nome = st.text_input("Nome do Produto")
    preco = st.number_input("Preço (R$)", min_value=0.0, step=0.5)
    estoque = st.number_input("Estoque", min_value=0, step=1)
    imagem = st.file_uploader("Imagem do Produto", type=["jpg", "jpeg", "png"])
    submitted = st.form_submit_button("Cadastrar")

    if submitted and nome:
        nome_arquivo = ""
        if imagem:
            nome_arquivo = nome.lower().replace(" ", "_") + ".png"
            img = Image.open(imagem)
            img.save(os.path.join(IMAGEM_DIR, nome_arquivo))

        produtos.append({
            "nome": nome,
            "preco": preco,
            "estoque": estoque,
            "imagem": nome_arquivo
        })
        salvar_produtos(produtos)
        st.success("Produto cadastrado com sucesso!")

st.markdown("---")
st.subheader("🧾 Produtos Cadastrados")
for p in produtos:
    col1, col2 = st.columns([1, 3])
    with col1:
        if p["imagem"]:
            st.image(f"assets/produtos/{p['imagem']}", use_column_width=True)
    with col2:
        st.write(f"**{p['nome']}** - R$ {p['preco']:.2f} | Estoque: {p['estoque']}")
