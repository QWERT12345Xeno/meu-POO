import streamlit as st
import time
from service import Service

class ClienteUI:
    def listar_produtos():
        st.header("Listar Produtos")
        produtos = Service.produto_listar()
        if len(produtos) == 0: st.write("Nenhum produto cadastrado")
        else:
            list_dic = []
            for obj in produtos: list_dic.append(obj.to_json())
            st.dataframe(list_dic)

    def inserir_carrinho():
        st.header("Inserir Produto no Carrinho")
        produtos = Service.produto_listar()
        if len(produtos) == 0: st.write("Nenhum produto cadastrado")
        else:
            op = st.selectbox("Selecione o produto", produtos)
            qtd = st.number_input("Informe a quantidade", min_value=1, step=1)
            if st.button("Inserir no Carrinho"):
                if qtd > op.get_estoque():
                    st.error("Quantidade indisponível em estoque")
                else:
                    Service.carrinho_inserir(st.session_state["cliente_id"], op.get_id(), int(qtd))
                    st.success("Produto inserido no carrinho")
                    time.sleep(2)
                    st.rerun()

    def visualizar_carrinho():
        st.header("Visualizar o Carrinho")
        itens = Service.carrinho_listar(st.session_state["cliente_id"])
        if len(itens) == 0: st.write("Carrinho vazio")
        else:
            st.dataframe(itens)
            venda = Service.carrinho_buscar(st.session_state["cliente_id"])
            if venda != None:
                st.write(f"Total: R$ {venda.get_total():.2f}")

    def comprar_carrinho():
        st.header("Comprar o Carrinho")
        itens = Service.carrinho_listar(st.session_state["cliente_id"])
        if len(itens) == 0: st.write("Carrinho vazio")
        else:
            st.dataframe(itens)
            venda = Service.carrinho_buscar(st.session_state["cliente_id"])
            if venda != None:
                st.write(f"Total a pagar: R$ {venda.get_total():.2f}")
            if st.button("Confirmar Compra"):
                Service.carrinho_comprar(st.session_state["cliente_id"])
                st.success("Compra realizada com sucesso")
                time.sleep(2)
                st.rerun()

    def listar_compras():
        st.header("Listar Minhas Compras")
        vendas = Service.venda_listar_cliente(st.session_state["cliente_id"])
        if len(vendas) == 0: st.write("Nenhuma compra realizada")
        else: st.dataframe(vendas)
