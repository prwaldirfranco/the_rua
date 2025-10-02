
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
import uuid

st.set_page_config(page_title="Gerenciar Usuários - THE RUA", layout="wide")
st.title("👥 Gerenciar Usuários")

USUARIOS_PATH = "data/usuarios.json"

def carregar_usuarios():
    if os.path.exists(USUARIOS_PATH):
        with open(USUARIOS_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salvar_usuarios(lista):
    with open(USUARIOS_PATH, "w", encoding="utf-8") as f:
        json.dump(lista, f, indent=4, ensure_ascii=False)

usuarios = carregar_usuarios()

st.subheader("➕ Cadastrar Novo Usuário")

with st.form("form_usuario"):
    novo_usuario = st.text_input("Nome de Usuário")
    nova_senha = st.text_input("Senha", type="password")
    nivel = st.selectbox("Nível de Acesso", ["admin", "atendente"])
    submitted = st.form_submit_button("Cadastrar")

    if submitted:
        if any(u["usuario"] == novo_usuario for u in usuarios):
            st.warning("Este nome de usuário já existe.")
        else:
            usuarios.append({
                "id": str(uuid.uuid4()),
                "usuario": novo_usuario,
                "senha": nova_senha,
                "nivel": nivel
            })
            salvar_usuarios(usuarios)
            st.success(f"Usuário '{novo_usuario}' cadastrado com sucesso!")
            st.rerun()

st.markdown("---")
st.subheader("📋 Lista de Usuários")

for u in usuarios:
    col1, col2, col3, col4 = st.columns([3, 2, 2, 1])
    col1.write(f"👤 {u['usuario']}")
    col2.write(f"🔑 {u['nivel'].capitalize()}")
    if col4.button("🗑️ Excluir", key=u['id']):
        usuarios = [usr for usr in usuarios if usr['id'] != u['id']]
        salvar_usuarios(usuarios)
        st.warning(f"Usuário '{u['usuario']}' excluído.")
        st.rerun()
