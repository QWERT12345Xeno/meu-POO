import streamlit as st
import time
from service import Service

class AbrirContaUI:
    def main():
        st.header("Abrir Conta no Sistema")
        perfil = st.selectbox("Tipo de conta", ["Cliente", "Entregador"])
        nome = st.text_input("Informe o nome")
        email = st.text_input("Informe o e-mail")
        fone = st.text_input("Informe o fone")
        senha = st.text_input("Informe a senha", type="password")
        if st.button("Inserir"):
            try:
                if perfil == "Cliente":
                    Service.cliente_inserir(nome, email, fone, senha)
                else:
                    Service.entregador_inserir(nome, email, fone, senha)
                st.success("Conta criada com sucesso")
                time.sleep(2)
                st.rerun()
            except ValueError as erro:
                st.error(erro)
