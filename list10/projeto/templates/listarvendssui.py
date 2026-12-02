import streamlit as st
from service import Service

class ListarVendasUI:
    def main():
        st.header("Listar as Vendas")
        vendas = Service.venda_listar()
        if len(vendas) == 0: st.write("Nenhuma venda realizada")
        else: st.dataframe(vendas)
