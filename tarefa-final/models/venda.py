import json
from datetime import datetime
from models.dao import DAO

class Venda:
    def __init__(self, id, data, carrinho, total, id_cliente, id_entregador=0, situacao="Pedido realizado"):
        self.set_id(id)
        self.set_data(data)
        self.set_carrinho(carrinho)
        self.set_total(total)
        self.set_id_cliente(id_cliente)
        self.set_id_entregador(id_entregador)
        self.set_situacao(situacao)

    def get_id(self): return self.__id
    def get_data(self): return self.__data
    def get_carrinho(self): return self.__carrinho
    def get_total(self): return self.__total
    def get_id_cliente(self): return self.__id_cliente
    def get_id_entregador(self): return self.__id_entregador
    def get_situacao(self): return self.__situacao

    def set_id(self, id):
        if id < 0: raise ValueError("Id inválido")
        self.__id = id

    def set_data(self, data):
        if data > datetime.now(): raise ValueError("Data não pode estar no futuro")
        self.__data = data

    def set_carrinho(self, carrinho):
        self.__carrinho = carrinho

    def set_total(self, total):
        if total < 0: raise ValueError("Total não pode ser negativo")
        self.__total = total

    def set_id_cliente(self, id_cliente):
        if id_cliente < 0: raise ValueError("Cliente inválido")
        self.__id_cliente = id_cliente

    def set_id_entregador(self, id_entregador):
        if id_entregador < 0: raise ValueError("Entregador inválido")
        self.__id_entregador = id_entregador

    def set_situacao(self, situacao):
        if situacao == "": raise ValueError("Situação inválida")
        self.__situacao = situacao

    def __str__(self):
        return f"{self.__id} - {self.__data.strftime('%d/%m/%Y %H:%M')} - R$ {self.__total:.2f} - {self.__situacao}"

    def to_json(self):
        return {
            "id": self.__id,
            "data": self.__data.isoformat(),
            "carrinho": self.__carrinho,
            "total": self.__total,
            "id_cliente": self.__id_cliente,
            "id_entregador": self.__id_entregador,
            "situacao": self.__situacao
        }

class VendaDAO(DAO):
    objetos = []

    @classmethod
    def abrir(cls):
        cls.objetos = []
        try:
            with open("vendas.json", mode="r") as arquivo:
                list_dic = json.load(arquivo)
                for dic in list_dic:
                    obj = Venda(
                        dic["id"],
                        datetime.fromisoformat(dic["data"]),
                        dic["carrinho"],
                        dic["total"],
                        dic["id_cliente"],
                        dic.get("id_entregador", 0),
                        dic.get("situacao", "Pedido realizado")
                    )
                    cls.objetos.append(obj)
        except FileNotFoundError:
            pass

    @classmethod
    def salvar(cls):
        with open("vendas.json", mode="w") as arquivo:
            json.dump(cls.objetos, arquivo, default=Venda.to_json)
