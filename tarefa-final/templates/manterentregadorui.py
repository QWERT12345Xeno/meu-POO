import streamlit as st
import time
from service import Service

class ManterEntregadorUI:
    def main():
        st.header("Cadastro de Entregadores")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1: ManterEntregadorUI.listar()
        with tab2: ManterEntregadorUI.inserir()
        with tab3: ManterEntregadorUI.atualizar()
        with tab4: ManterEntregadorUI.excluir()

    def listar():
        entregadores = Service.entregador_listar()
        if len(entregadores) == 0: st.write("Nenhum entregador cadastrado")
        else:
            list_dic = []
            for obj in entregadores: list_dic.append(obj.to_json())
            st.dataframe(list_dic)

    def inserir():
        nome = st.text_input("Informe o nome")
        email = st.text_input("Informe o e-mail")
        fone = st.text_input("Informe o fone")
        senha = st.text_input("Informe a senha", type="password")
        if st.button("Inserir"):
            try:
                Service.entregador_inserir(nome, email, fone, senha)
                st.success("Entregador inserido com sucesso")
                time.sleep(2)
                st.rerun()
            except ValueError as erro:
                st.error(erro)

    def atualizar():
        entregadores = Service.entregador_listar()
        if len(entregadores) == 0: st.write("Nenhum entregador cadastrado")
        else:
            op = st.selectbox("Atualização de Entregadores", entregadores)
            nome = st.text_input("Novo nome", op.get_nome())
            email = st.text_input("Novo e-mail", op.get_email())
            fone = st.text_input("Novo fone", op.get_fone())
            senha = st.text_input("Nova senha", op.get_senha(), type="password")
            if st.button("Atualizar"):
                try:
                    Service.entregador_atualizar(op.get_id(), nome, email, fone, senha)
                    st.success("Entregador atualizado com sucesso")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)

    def excluir():
        entregadores = Service.entregador_listar()
        if len(entregadores) == 0: st.write("Nenhum entregador cadastrado")
        else:
            op = st.selectbox("Exclusão de Entregadores", entregadores)
            if st.button("Excluir"):
                try:
                    Service.entregador_excluir(op.get_id())
                    st.success("Entregador excluído com sucesso")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)
