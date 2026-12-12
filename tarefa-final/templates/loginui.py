import streamlit as st
from service import Service

class LoginUI:
    def main():
        st.header("Entrar no Sistema")
        email = st.text_input("Informe o e-mail")
        senha = st.text_input("Informe a senha", type="password")
        if st.button("Entrar"):
            u = Service.autenticar(email, senha)
            if u == None:
                st.error("E-mail ou senha inválidos")
            else:
                st.session_state["usuario_id"] = u["id"]
                st.session_state["usuario_nome"] = u["nome"]
                st.session_state["usuario_perfil"] = u["perfil"]
                st.rerun()
