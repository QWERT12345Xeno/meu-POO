from datetime import datetime
from models.cliente import Cliente, ClienteDAO
from models.categoria import Categoria, CategoriaDAO
from models.produto import Produto, ProdutoDAO
from models.venda import Venda, VendaDAO
from models.vendaitem import VendaItem, VendaItemDAO

class Service:
    def cliente_admin():
        for obj in ClienteDAO.listar():
            if obj.get_email() == "admin": return
        c = Cliente(0, "admin", "admin", "0000", "1234")
        ClienteDAO.inserir(c)

    def cliente_autenticar(email, senha):
        for obj in ClienteDAO.listar():
            if obj.get_email() == email and obj.get_senha() == senha:
                return {"id": obj.get_id(), "nome": obj.get_nome()}
        return None

    def cliente_inserir(nome, email, fone, senha):
        for obj in ClienteDAO.listar():
            if obj.get_email() == email:
                raise ValueError("E-mail já cadastrado")
        c = Cliente(0, nome, email, fone, senha)
        ClienteDAO.inserir(c)

    def cliente_listar():
        return ClienteDAO.listar()

    def cliente_listar_id(id):
        return ClienteDAO.listar_id(id)

    def cliente_atualizar(id, nome, email, fone, senha):
        for obj in ClienteDAO.listar():
            if obj.get_email() == email and obj.get_id() != id:
                raise ValueError("E-mail já cadastrado para outro cliente")
        c = Cliente(id, nome, email, fone, senha)
        ClienteDAO.atualizar(c)

    def cliente_excluir(id):
        for v in VendaDAO.listar():
            if v.get_id_cliente() == id:
                raise ValueError("Cliente possui carrinho ou vendas cadastradas")
        c = Cliente(id, "a", "a", "a", "a")
        ClienteDAO.excluir(c)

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

    def produto_inserir(descricao, preco, estoque, id_categoria):
        for obj in ProdutoDAO.listar():
            if obj.get_descricao() == descricao:
                raise ValueError("Produto já cadastrado")
        p = Produto(0, descricao, preco, estoque, id_categoria)
        ProdutoDAO.inserir(p)

    def produto_listar():
        return ProdutoDAO.listar()

    def produto_listar_id(id):
        return ProdutoDAO.listar_id(id)

    def produto_atualizar(id, descricao, preco, estoque, id_categoria):
        for obj in ProdutoDAO.listar():
            if obj.get_descricao() == descricao and obj.get_id() != id:
                raise ValueError("Produto já cadastrado")
        p = Produto(id, descricao, preco, estoque, id_categoria)
        ProdutoDAO.atualizar(p)

    def produto_excluir(id):
        for item in VendaItemDAO.listar():
            if item.get_id_produto() == id:
                raise ValueError("Produto incluído em carrinho ou já vendido")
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
        total = 0.0
        for item in VendaItemDAO.listar():
            if item.get_id_venda() == venda.get_id():
                total += item.get_qtd() * item.get_preco()
        venda.set_total(total)
        VendaDAO.atualizar(venda)

    def carrinho_listar(id_cliente):
        venda = Service.carrinho_buscar(id_cliente)
        if venda == None: return []
        itens = []
        for item in VendaItemDAO.listar():
            if item.get_id_venda() == venda.get_id():
                prod = ProdutoDAO.listar_id(item.get_id_produto())
                desc = prod.get_descricao() if prod != None else ""
                itens.append({
                    "id": item.get_id(),
                    "produto": desc,
                    "qtd": item.get_qtd(),
                    "preco": item.get_preco(),
                    "subtotal": item.get_qtd() * item.get_preco()
                })
        return itens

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
        VendaDAO.atualizar(venda)

    def venda_listar():
        vendas = []
        for v in VendaDAO.listar():
            if v.get_carrinho() == False:
                cli = ClienteDAO.listar_id(v.get_id_cliente())
                nome = cli.get_nome() if cli != None else ""
                vendas.append({
                    "id": v.get_id(),
                    "data": v.get_data().strftime("%d/%m/%Y %H:%M"),
                    "cliente": nome,
                    "total": v.get_total()
                })
        return vendas

    def venda_listar_cliente(id_cliente):
        vendas = []
        for v in VendaDAO.listar():
            if v.get_carrinho() == False and v.get_id_cliente() == id_cliente:
                vendas.append({
                    "id": v.get_id(),
                    "data": v.get_data().strftime("%d/%m/%Y %H:%M"),
                    "total": v.get_total()
                })
        return vendas
