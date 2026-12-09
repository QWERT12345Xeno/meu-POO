import json
from models.dao import DAO
class VendaItem:
    def __init__(self, id, qtd, preco, id_venda, id_produto):
        self.set_id(id)
        self.set_qtd(qtd)
        self.set_preco(preco)
        self.set_id_venda(id_venda)
        self.set_id_produto(id_produto)

    def get_id(self): return self.__id
    def get_qtd(self): return self.__qtd
    def get_preco(self): return self.__preco
    def get_id_venda(self): return self.__id_venda
    def get_id_produto(self): return self.__id_produto

    def set_id(self, id):
        if id < 0: raise ValueError("Id inválido")
        self.__id = id

    def set_qtd(self, qtd):
        if qtd <= 0: raise ValueError("Quantidade deve ser maior que zero")
        self.__qtd = qtd

    def set_preco(self, preco):
        if preco < 0: raise ValueError("Preço não pode ser negativo")
        self.__preco = preco

    def set_id_venda(self, id_venda):
        if id_venda < 0: raise ValueError("Venda inválida")
        self.__id_venda = id_venda

    def set_id_produto(self, id_produto):
        if id_produto < 0: raise ValueError("Produto inválido")
        self.__id_produto = id_produto

    def __str__(self):
        return f"{self.__id} - {self.__qtd} - {self.__preco:.2f}"

    def to_json(self):
        return {
            "id": self.__id,
            "qtd": self.__qtd,
            "preco": self.__preco,
            "id_venda": self.__id_venda,
            "id_produto": self.__id_produto
        }


class VendaItemDAO(DAO):
    objetos = []

    @classmethod
    def abrir(cls):
        cls.objetos = []
        try:
            with open("vendaitens.json", mode="r") as arquivo:
                list_dic = json.load(arquivo)
                for dic in list_dic:
                    obj = VendaItem(dic["id"], dic["qtd"], dic["preco"], dic["id_venda"], dic["id_produto"])
                    cls.objetos.append(obj)
        except FileNotFoundError:
            pass

    @classmethod
    def salvar(cls):
        with open("vendaitens.json", mode="w") as arquivo:
            json.dump(cls.objetos, arquivo, default=VendaItem.to_json)


    @classmethod
    def atualizar(cls, obj):
        aux = cls.listar_id(obj.get_id())
        if aux != None:
            cls.objetos.remove(aux)
            cls.objetos.append(obj)
            cls.salvar()

    @classmethod
    def excluir(cls, obj):
        aux = cls.listar_id(obj.get_id())
        if aux != None:
            cls.objetos.remove(aux)
            cls.salvar()

    @classmethod
    def abrir(cls):
        cls.objetos = []
        try:
            with open("vendaitens.json", mode="r") as arquivo:
                list_dic = json.load(arquivo)
                for dic in list_dic:
                    obj = VendaItem(dic["id"], dic["qtd"], dic["preco"], dic["id_venda"], dic["id_produto"])
                    cls.objetos.append(obj)
        except FileNotFoundError:
            pass

    @classmethod
    def salvar(cls):
        with open("vendaitens.json", mode="w") as arquivo:
            json.dump(cls.objetos, arquivo, default=VendaItem.to_json)
