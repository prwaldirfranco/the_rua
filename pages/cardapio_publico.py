
import streamlit as st
import json
import os

st.set_page_config(page_title="Cardápio - THE RUA", layout="wide")

PRODUTOS_PATH = "data/produtos.json"

st.title("🌐 Cardápio Público")

st.markdown("Veja abaixo os produtos disponíveis em nossa hamburgueria:")

def carregar_produtos():
    if os.path.exists(PRODUTOS_PATH):
        with open(PRODUTOS_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

produtos = carregar_produtos()

if not produtos:
    st.info("Nenhum produto cadastrado ainda.")
else:
    for p in produtos:
        with st.container():
            col1, col2 = st.columns([1, 3])
            with col1:
                if p["imagem"]:
                    st.image(f"assets/produtos/{p['imagem']}", use_container_width=True)
            with col2:
                st.subheader(p["nome"])
                st.write(f"Preço: R$ {p['preco']:.2f}")
                st.write(f"Estoque disponível: {p['estoque']}")
                msg = f"Olá! Gostaria de pedir o {p['nome']}."
                link = f"https://wa.me/55SEUNUMEROAQUI?text={msg.replace(' ', '%20')}"
                st.markdown(f"[📲 Pedir pelo WhatsApp]({link})", unsafe_allow_html=True)
