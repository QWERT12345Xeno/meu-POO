from templates.manterclienteui import ManterClienteUI
from templates.manterentregadorui import ManterEntregadorUI
from templates.mantercategoriaui import ManterCategoriaUI
from templates.manterprodutoui import ManterProdutoUI
from templates.reajustarprodutoui import ReajustarProdutoUI
from templates.distribuirentregaui import DistribuirEntregaUI
from templates.loginui import LoginUI
from templates.abrircontaui import AbrirContaUI
from templates.listarvendasui import ListarVendasUI
from templates.clienteui import ClienteUI
from templates.entregadorui import EntregadorUI
from templates.perfilui import PerfilUI
from service import Service
import streamlit as st

class IndexUI:

    def menu_visitante():
        op = st.sidebar.selectbox("Menu", ["Entrar no Sistema", "Abrir Conta"])
        if op == "Entrar no Sistema": LoginUI.main()
        if op == "Abrir Conta": AbrirContaUI.main()

    def menu_admin():
        op = st.sidebar.selectbox("Menu", [
            "Clientes",
            "Entregadores",
            "Categorias",
            "Produtos",
            "Reajustar Preços",
            "Distribuir Entrega",
            "Listar Vendas"
        ])
        if op == "Clientes": ManterClienteUI.main()
        if op == "Entregadores": ManterEntregadorUI.main()
        if op == "Categorias": ManterCategoriaUI.main()
        if op == "Produtos": ManterProdutoUI.main()
        if op == "Reajustar Preços": ReajustarProdutoUI.main()
        if op == "Distribuir Entrega": DistribuirEntregaUI.main()
        if op == "Listar Vendas": ListarVendasUI.main()

    def menu_cliente():
        op = st.sidebar.selectbox("Menu", [
            "Listar Produtos",
            "Inserir Produto no Carrinho",
            "Visualizar o Carrinho",
            "Comprar o Carrinho",
            "Listar Minhas Compras",
            "Avaliar Produtos",
            "Visualizar Perfil"
        ])
        if op == "Listar Produtos": ClienteUI.listar_produtos()
        if op == "Inserir Produto no Carrinho": ClienteUI.inserir_carrinho()
        if op == "Visualizar o Carrinho": ClienteUI.visualizar_carrinho()
        if op == "Comprar o Carrinho": ClienteUI.comprar_carrinho()
        if op == "Listar Minhas Compras": ClienteUI.listar_compras()
        if op == "Avaliar Produtos": ClienteUI.avaliar_produtos()
        if op == "Visualizar Perfil": PerfilUI.main()
    def menu_entregador():
        op = st.sidebar.selectbox("Menu", [
            "Visualizar Minhas Entregas",
            "Confirmar Entrega",
            "Visualizar Perfil"
        ])
        if op == "Visualizar Minhas Entregas": EntregadorUI.visualizar_entregas()
        if op == "Confirmar Entrega": EntregadorUI.confirmar_entrega()
        if op == "Visualizar Perfil": PerfilUI.main()

    def sair_do_sistema():
        if st.sidebar.button("Sair"):
            del st.session_state["usuario_id"]
            del st.session_state["usuario_nome"]
            del st.session_state["usuario_perfil"]
            st.rerun()

    def sidebar():
        if "usuario_id" not in st.session_state:
            IndexUI.menu_visitante()
        else:
            perfil = st.session_state["usuario_perfil"]
            st.sidebar.write("Bem-vindo(a), " + st.session_state["usuario_nome"])
            if perfil == "admin": IndexUI.menu_admin()
            elif perfil == "cliente": IndexUI.menu_cliente()
            else: IndexUI.menu_entregador()
            IndexUI.sair_do_sistema()

    def main():
        Service.cliente_admin()
        IndexUI.sidebar()

IndexUI.main()
