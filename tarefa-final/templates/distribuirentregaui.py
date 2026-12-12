import streamlit as st
import time
from service import Service

class DistribuirEntregaUI:
    def main():
        st.header("Distribuir Entrega")
        vendas = Service.venda_listar_pendentes_entrega()
        entregadores = Service.entregador_listar()
        if len(vendas) == 0:
            st.write("Nenhum pedido aguardando envio")
        elif len(entregadores) == 0:
            st.write("Nenhum entregador cadastrado")
        else:
            venda = st.selectbox("Selecione o pedido", vendas)
            entregador = st.selectbox("Selecione o entregador", entregadores)
            if st.button("Distribuir"):
                try:
                    Service.venda_distribuir_entrega(venda.get_id(), entregador.get_id())
                    st.success("Entrega distribuída com sucesso")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)
