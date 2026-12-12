import base64
import streamlit as st
import time
from service import Service

class ClienteUI:
    def listar_produtos():
        st.header("Listar Produtos")
        produtos = Service.produto_listar()
        if len(produtos) == 0: st.write("Nenhum produto cadastrado")
        else:
            for obj in produtos:
                col1, col2 = st.columns([1, 4])
                with col1:
                    if obj.get_imagem() != "":
                        st.image(base64.b64decode(obj.get_imagem()), width=80)
                    else:
                        st.write("Sem imagem")
                with col2:
                    avaliacoes = Service.avaliacao_listar_produto(obj.get_id())
                    media = Service.avaliacao_media_produto(obj.get_id())
                    texto_nota = f"⭐ {media:.1f}/5 ({len(avaliacoes)} avaliações)" if len(avaliacoes) > 0 else "Sem avaliações"
                    st.write(f"**{obj.get_descricao()}** — {texto_nota}")
                    st.write(f"Preço: R$ {obj.get_preco():.2f} | Estoque: {obj.get_estoque()}")
                    for av in avaliacoes:
                        st.write(f"- **{av['cliente']}** ({av['nota']}/5): {av['comentario']}")
                st.divider()

    def inserir_carrinho():
        st.header("Inserir Produto no Carrinho")
        produtos = Service.produto_listar()
        if len(produtos) == 0: st.write("Nenhum produto cadastrado")
        else:
            op = st.selectbox("Selecione o produto", produtos)
            qtd = st.number_input("Informe a quantidade", min_value=1, step=1)
            if st.button("Inserir no Carrinho"):
                try:
                    Service.carrinho_inserir(st.session_state["usuario_id"], op.get_id(), int(qtd))
                    st.success("Produto inserido no carrinho")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)

    def visualizar_carrinho():
        st.header("Visualizar o Carrinho")
        id_cliente = st.session_state["usuario_id"]
        itens = Service.carrinho_listar(id_cliente)
        if len(itens) == 0: st.write("Carrinho vazio")
        else:
            for item in itens:
                col1, col2, col3 = st.columns([1, 4, 1])
                with col1:
                    if item["imagem"] != "":
                        st.image(base64.b64decode(item["imagem"]), width=80)
                    else:
                        st.write("Sem imagem")
                with col2:
                    st.write(f"**{item['produto']}**")
                    st.write(f"Qtd: {item['qtd']} | Unitário: R$ {item['preco']:.2f} | Subtotal: R$ {item['subtotal']:.2f}")
                with col3:
                    if st.button("Remover", key=f"rem_{item['id']}"):
                        try:
                            Service.carrinho_remover_item(id_cliente, item["id"])
                            st.rerun()
                        except ValueError as erro:
                            st.error(erro)
                st.divider()
            venda = Service.carrinho_buscar(id_cliente)
            if venda != None:
                st.write(f"**Total: R$ {venda.get_total():.2f}**")

    def comprar_carrinho():
        st.header("Comprar o Carrinho")
        id_cliente = st.session_state["usuario_id"]
        itens = Service.carrinho_listar(id_cliente)
        if len(itens) == 0: st.write("Carrinho vazio")
        else:
            for item in itens:
                col1, col2 = st.columns([1, 4])
                with col1:
                    if item["imagem"] != "":
                        st.image(base64.b64decode(item["imagem"]), width=80)
                with col2:
                    st.write(f"{item['produto']} - Qtd: {item['qtd']} - Subtotal: R$ {item['subtotal']:.2f}")
            venda = Service.carrinho_buscar(id_cliente)
            if venda != None:
                st.write(f"**Total a pagar: R$ {venda.get_total():.2f}**")
            if st.button("Confirmar Compra"):
                try:
                    Service.carrinho_comprar(id_cliente)
                    st.success("Compra realizada com sucesso")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)

    def listar_compras():
        st.header("Listar Minhas Compras")
        id_cliente = st.session_state["usuario_id"]
        vendas = Service.venda_listar_cliente(id_cliente)
        if len(vendas) == 0: st.write("Nenhuma compra realizada")
        else:
            for v in vendas:
                st.subheader(f"Pedido #{v['id']} - {v['data']} - {v['situacao']} - Total: R$ {v['total']:.2f}")
                for item in v["itens"]:
                    col1, col2 = st.columns([1, 4])
                    with col1:
                        if item["imagem"] != "":
                            st.image(base64.b64decode(item["imagem"]), width=80)
                        else:
                            st.write("Sem imagem")
                    with col2:
                        st.write(f"**{item['produto']}**")
                        st.write(f"Qtd: {item['qtd']} | Unitário: R$ {item['preco']:.2f} | Subtotal: R$ {item['subtotal']:.2f}")
                if v["situacao"] == "Pedido realizado":
                    if st.button("Cancelar Pedido", key=f"canc_{v['id']}"):
                        try:
                            Service.venda_cancelar_cliente(id_cliente, v["id"])
                            st.success("Pedido cancelado")
                            time.sleep(2)
                            st.rerun()
                        except ValueError as erro:
                            st.error(erro)
                st.divider()

    def avaliar_produtos():
        st.header("Avaliar Produtos")
        id_cliente = st.session_state["usuario_id"]
        produtos = Service.produtos_entregues_cliente(id_cliente)
        if len(produtos) == 0:
            st.write("Nenhum produto entregue disponível para avaliação")
        else:
            op = st.selectbox("Selecione o produto", produtos)
            nota = st.slider("Nota (1 a 5)", min_value=1, max_value=5, value=5)
            comentario = st.text_input("Comentário")
            if st.button("Enviar Avaliação"):
                try:
                    Service.avaliacao_inserir(id_cliente, op.get_id(), int(nota), comentario)
                    st.success("Avaliação registrada com sucesso")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)