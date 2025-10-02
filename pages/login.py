
import streamlit as st
import json
import os

USUARIOS_PATH = "data/usuarios.json"

def carregar_usuarios():
    if os.path.exists(USUARIOS_PATH):
        with open(USUARIOS_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

usuarios = carregar_usuarios()

st.title("🔐 Login")

if "logado" not in st.session_state:
    st.session_state["logado"] = False
    st.session_state["usuario"] = ""
    st.session_state["nivel"] = ""

if not st.session_state["logado"]:
    username = st.text_input("Usuário")
    password = st.text_input("Senha", type="password")

    if st.button("Entrar"):
        user = next((u for u in usuarios if u["usuario"] == username and u["senha"] == password), None)
        if user:
            st.session_state["logado"] = True
            st.session_state["usuario"] = user["usuario"]
            st.session_state["nivel"] = user["nivel"]
            st.success(f"Bem-vindo, {user['usuario']}!")
            st.rerun()

        else:
            st.error("Usuário ou senha inválidos.")
else:
    st.success(f"Usuário logado: {st.session_state['usuario']} ({st.session_state['nivel']})")
    if st.button("Sair"):
        st.session_state["logado"] = False
        st.session_state["usuario"] = ""
        st.session_state["nivel"] = ""
        st.rerun()

