
import streamlit as st
import os

st.set_page_config(page_title="THE RUA - Hamburgueria", layout="wide")

st.markdown("""
    <style>
        .logo {
            text-align: center;
            margin-bottom: 20px;
        }
        .logo img {
            width: 120px;
        }
        .titulo {
            font-size: 2em;
            text-align: center;
            font-weight: bold;
        }
    </style>
""", unsafe_allow_html=True)

st.sidebar.image("assets/logo.png", use_container_width=True)
st.sidebar.title("🍔 Menu")

usuario = st.session_state.get("usuario", "")
nivel = st.session_state.get("nivel", "")

# Menus por nível
if st.session_state.get("logado") and nivel == "admin":
    st.sidebar.page_link("pages/painel_admin.py", label="📊 Painel Admin")
    st.sidebar.page_link("pages/novo_pedido.py", label="🛒 Novo Pedido")
    st.sidebar.page_link("pages/controle_pedidos.py", label="🧑‍🍳 Cozinha")
    st.sidebar.page_link("pages/painel_entregador.py", label="🚚 Entregador")
    st.sidebar.page_link("pages/exportar_vendas.py", label="📤 Exportar Vendas")
    st.sidebar.page_link("pages/relatorios.py", label="📈 Relatórios")
    st.sidebar.page_link("pages/cadastro_produto.py", label="📦 Produtos")
    st.sidebar.page_link("pages/gerenciar_usuarios.py", label="👥 Usuários")
elif st.session_state.get("logado") and nivel == "atendente":
    st.sidebar.page_link("pages/novo_pedido.py", label="🛒 Novo Pedido")
    st.sidebar.page_link("pages/controle_pedidos.py", label="🧑‍🍳 Cozinha")
    st.sidebar.page_link("pages/painel_entregador.py", label="🚚 Entregador")
else:
    st.sidebar.page_link("pages/login.py", label="🔐 Login")

# Acesso público ao cardápio
st.sidebar.page_link("pages/cardapio_publico.py", label="🌐 Cardápio Público")

st.markdown('<div class="logo"><img src="assets/logo.png" /></div>', unsafe_allow_html=True)
st.markdown('<div class="titulo">Bem-vindo ao Sistema da THE RUA 🍔</div>', unsafe_allow_html=True)
