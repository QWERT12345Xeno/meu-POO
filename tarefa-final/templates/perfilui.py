import streamlit as st
import time
from service import Service

class PerfilUI:
    def main():
        st.header("Visualizar Perfil")
        id = st.session_state["usuario_id"]
        perfil = st.session_state["usuario_perfil"]
        obj = Service.cliente_listar_id(id) if perfil == "cliente" else Service.entregador_listar_id(id)
        if obj == None:
            st.error("Usuário não encontrado")
            return
        nome = st.text_input("Nome", obj.get_nome())
        email = st.text_input("E-mail", obj.get_email())
        fone = st.text_input("Fone", obj.get_fone())
        senha = st.text_input("Senha", obj.get_senha(), type="password")
        if st.button("Atualizar Perfil"):
            try:
                if perfil == "cliente":
                    Service.cliente_atualizar(id, nome, email, fone, senha)
                else:
                    Service.entregador_atualizar(id, nome, email, fone, senha)
                st.session_state["usuario_nome"] = nome
                st.success("Perfil atualizado com sucesso")
                time.sleep(2)
                st.rerun()
            except ValueError as erro:
                st.error(erro)
