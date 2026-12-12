from datetime import datetime
from models.cliente import Cliente, ClienteDAO
from models.entregador import Entregador, EntregadorDAO
from models.categoria import Categoria, CategoriaDAO
from models.produto import Produto, ProdutoDAO
from models.venda import Venda, VendaDAO
from models.vendaitem import VendaItem, VendaItemDAO
from models.avaliacao import Avaliacao, AvaliacaoDAO
class Service:
    def cliente_admin():
        for obj in ClienteDAO.listar():
            if obj.get_email() == "admin": return
        c = Cliente(0, "admin", "admin", "0000", "1234")
        ClienteDAO.inserir(c)

    def autenticar(email, senha):
        for obj in ClienteDAO.listar():
            if obj.get_email() == email and obj.get_senha() == senha:
                perfil = "admin" if obj.get_email() == "admin" else "cliente"
                return {"id": obj.get_id(), "nome": obj.get_nome(), "perfil": perfil}
        for obj in EntregadorDAO.listar():
            if obj.get_email() == email and obj.get_senha() == senha:
                return {"id": obj.get_id(), "nome": obj.get_nome(), "perfil": "entregador"}
        return None

    def email_existe(email, id_cliente=0, id_entregador=0):
        for obj in ClienteDAO.listar():
            if obj.get_email() == email and obj.get_id() != id_cliente:
                return True
        for obj in EntregadorDAO.listar():
            if obj.get_email() == email and obj.get_id() != id_entregador:
                return True
        return False

    def cliente_inserir(nome, email, fone, senha):
        if Service.email_existe(email):
            raise ValueError("E-mail já cadastrado")
        c = Cliente(0, nome, email, fone, senha)
        ClienteDAO.inserir(c)

    def cliente_listar():
        return ClienteDAO.listar()

    def cliente_listar_id(id):
        return ClienteDAO.listar_id(id)

    def cliente_atualizar(id, nome, email, fone, senha):
        if Service.email_existe(email, id_cliente=id):
            raise ValueError("E-mail já cadastrado para outro usuário")
        c = Cliente(id, nome, email, fone, senha)
        ClienteDAO.atualizar(c)

    def cliente_excluir(id):
        for v in VendaDAO.listar():
            if v.get_id_cliente() == id:
                raise ValueError("Cliente possui carrinho ou vendas cadastradas")
        c = Cliente(id, "a", "a", "a", "a")
        ClienteDAO.excluir(c)

    def entregador_inserir(nome, email, fone, senha):
        if Service.email_existe(email):
            raise ValueError("E-mail já cadastrado")
        e = Entregador(0, nome, email, fone, senha)
        EntregadorDAO.inserir(e)

    def entregador_listar():
        return EntregadorDAO.listar()

    def entregador_listar_id(id):
        return EntregadorDAO.listar_id(id)

    def entregador_atualizar(id, nome, email, fone, senha):
        if Service.email_existe(email, id_entregador=id):
            raise ValueError("E-mail já cadastrado para outro usuário")
        e = Entregador(id, nome, email, fone, senha)
        EntregadorDAO.atualizar(e)

    def entregador_excluir(id):
        for v in VendaDAO.listar():
            if v.get_id_entregador() == id:
                raise ValueError("Entregador possui entregas vinculadas")
        e = Entregador(id, "a", "a", "a", "a")
        EntregadorDAO.excluir(e)

    def categoria_inserir(descricao):
        for obj in CategoriaDAO.listar():
            if obj.get_descricao() == descricao:
                raise ValueError("Categoria já cadastrada")
        c = Categoria(0, descricao)
        CategoriaDAO.inserir(c)

    def categoria_listar():
        return CategoriaDAO.listar()

    def categoria_listar_id(id):
        return CategoriaDAO.listar_id(id)

    def categoria_atualizar(id, descricao):
        for obj in CategoriaDAO.listar():
            if obj.get_descricao() == descricao and obj.get_id() != id:
                raise ValueError("Categoria já cadastrada")
        c = Categoria(id, descricao)
        CategoriaDAO.atualizar(c)

    def categoria_excluir(id):
        for p in ProdutoDAO.listar():
            if p.get_id_categoria() == id:
                raise ValueError("Categoria possui produtos cadastrados")
        c = Categoria(id, "a")
        CategoriaDAO.excluir(c)

    def produto_inserir(descricao, preco, estoque, id_categoria, imagem=""):
        for obj in ProdutoDAO.listar():
            if obj.get_descricao() == descricao:
                raise ValueError("Produto já cadastrado")
        p = Produto(0, descricao, preco, estoque, id_categoria, imagem)
        ProdutoDAO.inserir(p)

    def produto_listar():
        return ProdutoDAO.listar()

    def produto_listar_id(id):
        return ProdutoDAO.listar_id(id)

    def produto_atualizar(id, descricao, preco, estoque, id_categoria, imagem=None):
        for obj in ProdutoDAO.listar():
            if obj.get_descricao() == descricao and obj.get_id() != id:
                raise ValueError("Produto já cadastrado")
        if imagem == None:
            atual = ProdutoDAO.listar_id(id)
            imagem = atual.get_imagem() if atual != None else ""
        p = Produto(id, descricao, preco, estoque, id_categoria, imagem)
        ProdutoDAO.atualizar(p)

    def produto_excluir(id):
        for item in VendaItemDAO.listar():
            if item.get_id_produto() == id:
                raise ValueError("Produto incluído em carrinho ou já vendido")
        for av in AvaliacaoDAO.listar():
            if av.get_id_produto() == id:
                raise ValueError("Produto possui avaliações cadastradas")
        p = Produto(id, "a", 0, 0, 0)
        ProdutoDAO.excluir(p)

    def produto_reajustar(percentual):
        if percentual == 0:
            raise ValueError("Percentual de reajuste não pode ser zero")
        for obj in ProdutoDAO.listar():
            novo_preco = obj.get_preco() * (1 + percentual / 100)
            obj.set_preco(novo_preco)
            ProdutoDAO.atualizar(obj)

    def carrinho_buscar(id_cliente):
        for v in VendaDAO.listar():
            if v.get_id_cliente() == id_cliente and v.get_carrinho() == True:
                return v
        return None

    def carrinho_inserir(id_cliente, id_produto, qtd):
        prod = ProdutoDAO.listar_id(id_produto)
        if prod == None: raise ValueError("Produto não encontrado")
        if qtd <= 0: raise ValueError("Quantidade deve ser maior que zero")
        if qtd > prod.get_estoque(): raise ValueError("Quantidade indisponível em estoque")
        venda = Service.carrinho_buscar(id_cliente)
        if venda == None:
            venda = Venda(0, datetime.now(), True, 0.0, id_cliente)
            VendaDAO.inserir(venda)
            venda = Service.carrinho_buscar(id_cliente)
        item_existente = None
        for item in VendaItemDAO.listar():
            if item.get_id_venda() == venda.get_id() and item.get_id_produto() == id_produto:
                item_existente = item
                break
        if item_existente != None:
            nova_qtd = item_existente.get_qtd() + qtd
            if nova_qtd > prod.get_estoque(): raise ValueError("Quantidade total excede o estoque disponível")
            item_existente.set_qtd(nova_qtd)
            item_existente.set_preco(prod.get_preco())
            VendaItemDAO.atualizar(item_existente)
        else:
            item = VendaItem(0, qtd, prod.get_preco(), venda.get_id(), id_produto)
            VendaItemDAO.inserir(item)
        Service.carrinho_recalcular(venda.get_id())

    def carrinho_recalcular(id_venda):
        venda = VendaDAO.listar_id(id_venda)
        if venda == None: return
        total = 0.0
        for item in VendaItemDAO.listar():
            if item.get_id_venda() == id_venda:
                total += item.get_qtd() * item.get_preco()
        venda.set_total(total)
        VendaDAO.atualizar(venda)

    def carrinho_remover_item(id_cliente, id_item):
        venda = Service.carrinho_buscar(id_cliente)
        if venda == None: raise ValueError("Carrinho vazio")
        item = VendaItemDAO.listar_id(id_item)
        if item == None or item.get_id_venda() != venda.get_id():
            raise ValueError("Item não encontrado no carrinho")
        VendaItemDAO.excluir(item)
        Service.carrinho_recalcular(venda.get_id())

    def avaliacao_inserir(id_cliente, id_produto, nota, comentario):
        comprou = False
        for v in VendaDAO.listar():
            if v.get_id_cliente() == id_cliente and v.get_carrinho() == False and v.get_situacao() == "Pedido entregue":
                for item in VendaItemDAO.listar():
                    if item.get_id_venda() == v.get_id() and item.get_id_produto() == id_produto:
                        comprou = True
                        break
        if not comprou:
            raise ValueError("Você só pode avaliar produtos de pedidos já entregues")
        for av in AvaliacaoDAO.listar():
            if av.get_id_cliente() == id_cliente and av.get_id_produto() == id_produto:
                av.set_nota(nota)
                av.set_comentario(comentario)
                AvaliacaoDAO.atualizar(av)
                return
        av = Avaliacao(0, id_produto, id_cliente, nota, comentario)
        AvaliacaoDAO.inserir(av)

    def avaliacao_listar_produto(id_produto):
        lista = []
        for av in AvaliacaoDAO.listar():
            if av.get_id_produto() == id_produto:
                cli = ClienteDAO.listar_id(av.get_id_cliente())
                nome = cli.get_nome() if cli != None else "Cliente"
                lista.append({
                    "cliente": nome,
                    "nota": av.get_nota(),
                    "comentario": av.get_comentario()
                })
        return lista

    def avaliacao_media_produto(id_produto):
        avaliacoes = Service.avaliacao_listar_produto(id_produto)
        if len(avaliacoes) == 0: return 0.0
        soma = sum(a["nota"] for a in avaliacoes)
        return soma / len(avaliacoes)

    def produtos_entregues_cliente(id_cliente):
        ids = []
        produtos = []
        for v in VendaDAO.listar():
            if v.get_id_cliente() == id_cliente and v.get_carrinho() == False and v.get_situacao() == "Pedido entregue":
                for item in VendaItemDAO.listar():
                    if item.get_id_venda() == v.get_id() and item.get_id_produto() not in ids:
                        prod = ProdutoDAO.listar_id(item.get_id_produto())
                        if prod != None:
                            ids.append(prod.get_id())
                            produtos.append(prod)
        return produtos

    def venda_itens_detalhados(id_venda):
        itens = []
        for item in VendaItemDAO.listar():
            if item.get_id_venda() == id_venda:
                prod = ProdutoDAO.listar_id(item.get_id_produto())
                desc = prod.get_descricao() if prod != None else ""
                img = prod.get_imagem() if prod != None else ""
                itens.append({
                    "id": item.get_id(),
                    "produto": desc,
                    "imagem": img,
                    "qtd": item.get_qtd(),
                    "preco": item.get_preco(),
                    "subtotal": item.get_qtd() * item.get_preco()
                })
        return itens

    def carrinho_listar(id_cliente):
        venda = Service.carrinho_buscar(id_cliente)
        if venda == None: return []
        return Service.venda_itens_detalhados(venda.get_id())

    def carrinho_comprar(id_cliente):
        venda = Service.carrinho_buscar(id_cliente)
        if venda == None: raise ValueError("Carrinho vazio")
        itens = []
        for item in VendaItemDAO.listar():
            if item.get_id_venda() == venda.get_id():
                itens.append(item)
        if len(itens) == 0: raise ValueError("Carrinho vazio")
        for item in itens:
            prod = ProdutoDAO.listar_id(item.get_id_produto())
            if prod == None: raise ValueError("Produto não encontrado")
            if item.get_qtd() > prod.get_estoque():
                raise ValueError(f"Estoque insuficiente para o produto {prod.get_descricao()}")
        for item in itens:
            prod = ProdutoDAO.listar_id(item.get_id_produto())
            prod.set_estoque(prod.get_estoque() - item.get_qtd())
            ProdutoDAO.atualizar(prod)
        venda.set_carrinho(False)
        venda.set_data(datetime.now())
        venda.set_situacao("Pedido realizado")
        VendaDAO.atualizar(venda)

    def venda_cancelar_cliente(id_cliente, id_venda):
        venda = VendaDAO.listar_id(id_venda)
        if venda == None or venda.get_id_cliente() != id_cliente or venda.get_carrinho() == True:
            raise ValueError("Pedido não encontrado")
        if venda.get_situacao() != "Pedido realizado":
            raise ValueError("Apenas pedidos ainda não enviados podem ser cancelados")
        itens = []
        for item in VendaItemDAO.listar():
            if item.get_id_venda() == venda.get_id():
                itens.append(item)
        for item in itens:
            prod = ProdutoDAO.listar_id(item.get_id_produto())
            if prod != None:
                prod.set_estoque(prod.get_estoque() + item.get_qtd())
                ProdutoDAO.atualizar(prod)
            VendaItemDAO.excluir(item)
        VendaDAO.excluir(venda)

    def venda_listar():
        vendas = []
        for v in VendaDAO.listar():
            if v.get_carrinho() == False:
                cli = ClienteDAO.listar_id(v.get_id_cliente())
                ent = EntregadorDAO.listar_id(v.get_id_entregador())
                nome_cli = cli.get_nome() if cli != None else ""
                nome_ent = ent.get_nome() if ent != None else "Não atribuído"
                vendas.append({
                    "id": v.get_id(),
                    "data": v.get_data().strftime("%d/%m/%Y %H:%M"),
                    "cliente": nome_cli,
                    "entregador": nome_ent,
                    "situacao": v.get_situacao(),
                    "total": v.get_total()
                })
        return vendas

    def venda_listar_pendentes_entrega():
        lista = []
        for v in VendaDAO.listar():
            if v.get_carrinho() == False and v.get_situacao() == "Pedido realizado":
                lista.append(v)
        return lista

    def venda_distribuir_entrega(id_venda, id_entregador):
        venda = VendaDAO.listar_id(id_venda)
        if venda == None or venda.get_carrinho() == True:
            raise ValueError("Venda inválida")
        ent = EntregadorDAO.listar_id(id_entregador)
        if ent == None:
            raise ValueError("Entregador inválido")
        venda.set_id_entregador(id_entregador)
        venda.set_situacao("Pedido enviado")
        VendaDAO.atualizar(venda)

    def venda_listar_entregador(id_entregador):
        vendas = []
        for v in VendaDAO.listar():
            if v.get_carrinho() == False and v.get_id_entregador() == id_entregador:
                cli = ClienteDAO.listar_id(v.get_id_cliente())
                nome_cli = cli.get_nome() if cli != None else ""
                vendas.append({
                    "id": v.get_id(),
                    "data": v.get_data().strftime("%d/%m/%Y %H:%M"),
                    "cliente": nome_cli,
                    "situacao": v.get_situacao(),
                    "total": v.get_total()
                })
        return vendas

    def venda_listar_em_rota_entregador(id_entregador):
        lista = []
        for v in VendaDAO.listar():
            if v.get_carrinho() == False and v.get_id_entregador() == id_entregador and v.get_situacao() == "Pedido enviado":
                lista.append(v)
        return lista

    def venda_confirmar_entrega(id_entregador, id_venda):
        venda = VendaDAO.listar_id(id_venda)
        if venda == None or venda.get_id_entregador() != id_entregador:
            raise ValueError("Entrega não encontrada")
        if venda.get_situacao() != "Pedido enviado":
            raise ValueError("Pedido não está em rota de entrega")
        venda.set_situacao("Pedido entregue")
        VendaDAO.atualizar(venda)

    def venda_listar_cliente(id_cliente):
        vendas = []
        for v in VendaDAO.listar():
            if v.get_carrinho() == False and v.get_id_cliente() == id_cliente:
                vendas.append({
                    "id": v.get_id(),
                    "data": v.get_data().strftime("%d/%m/%Y %H:%M"),
                    "situacao": v.get_situacao(),
                    "total": v.get_total(),
                    "itens": Service.venda_itens_detalhados(v.get_id())
                })
        return vendas
