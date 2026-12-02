from templates.manterclienteui import ManterClienteUI
from templates.mantercategoriaui import ManterCategoriaUI
from templates.manterprodutoui import ManterProdutoUI
from templates.reajustarprodutoui import ReajustarProdutoUI
from templates.loginui import LoginUI
from templates.abrircontaui import AbrirContaUI
from templates.listarvendasui import ListarVendasUI
from templates.clienteui import ClienteUI
from service import Service
import streamlit as st

class IndexUI:

    def menu_visitante():
        op = st.sidebar.selectbox("Menu", ["Entrar no Sistema", "Abrir Conta"])
        if op == "Entrar no Sistema": LoginUI.main()
        if op == "Abrir Conta": AbrirContaUI.main()

    def menu_admin():
        op = st.sidebar.selectbox("Menu", ["Clientes", "Categorias", "Produtos", "Reajustar Preços", "Listar Vendas"])
        if op == "Clientes": ManterClienteUI.main()
        if op == "Categorias": ManterCategoriaUI.main()
        if op == "Produtos": ManterProdutoUI.main()
        if op == "Reajustar Preços": ReajustarProdutoUI.main()
        if op == "Listar Vendas": ListarVendasUI.main()

    def menu_cliente():
        op = st.sidebar.selectbox("Menu", [
            "Listar Produtos",
            "Inserir Produto no Carrinho",
            "Visualizar o Carrinho",
            "Comprar o Carrinho",
            "Listar Minhas Compras"
        ])
        if op == "Listar Produtos": ClienteUI.listar_produtos()
        if op == "Inserir Produto no Carrinho": ClienteUI.inserir_carrinho()
        if op == "Visualizar o Carrinho": ClienteUI.visualizar_carrinho()
        if op == "Comprar o Carrinho": ClienteUI.comprar_carrinho()
        if op == "Listar Minhas Compras": ClienteUI.listar_compras()

    def sair_do_sistema():
        if st.sidebar.button("Sair"):
            del st.session_state["cliente_id"]
            del st.session_state["cliente_nome"]
            st.rerun()

    def sidebar():
        if "cliente_id" not in st.session_state:
            IndexUI.menu_visitante()
        else:
            admin = st.session_state["cliente_nome"] == "admin"
            st.sidebar.write("Bem-vindo(a), " + st.session_state["cliente_nome"])
            if admin: IndexUI.menu_admin()
            else: IndexUI.menu_cliente()
            IndexUI.sair_do_sistema()

    def main():
        Service.cliente_admin()
        IndexUI.sidebar()

IndexUI.main()
