import streamlit as st
import time
from service import Service

class EntregadorUI:
    def visualizar_entregas():
        st.header("Visualizar Minhas Entregas")
        vendas = Service.venda_listar_entregador(st.session_state["usuario_id"])
        if len(vendas) == 0: st.write("Nenhuma entrega atribuída")
        else: st.dataframe(vendas)

    def confirmar_entrega():
        st.header("Confirmar Entrega")
        vendas = Service.venda_listar_em_rota_entregador(st.session_state["usuario_id"])
        if len(vendas) == 0: st.write("Nenhuma entrega pendente de confirmação")
        else:
            op = st.selectbox("Selecione o pedido entregue", vendas)
            if st.button("Confirmar Entrega"):
                try:
                    Service.venda_confirmar_entrega(st.session_state["usuario_id"], op.get_id())
                    st.success("Entrega confirmada com sucesso")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)
