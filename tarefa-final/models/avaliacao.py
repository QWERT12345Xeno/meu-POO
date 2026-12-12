import json
from models.dao import DAO

class Avaliacao:
    def __init__(self, id, id_produto, id_cliente, nota, comentario):
        self.set_id(id)
        self.set_id_produto(id_produto)
        self.set_id_cliente(id_cliente)
        self.set_nota(nota)
        self.set_comentario(comentario)

    def get_id(self): return self.__id
    def get_id_produto(self): return self.__id_produto
    def get_id_cliente(self): return self.__id_cliente
    def get_nota(self): return self.__nota
    def get_comentario(self): return self.__comentario

    def set_id(self, id):
        if id < 0: raise ValueError("Id inválido")
        self.__id = id

    def set_id_produto(self, id_produto):
        if id_produto <= 0: raise ValueError("Produto inválido")
        self.__id_produto = id_produto

    def set_id_cliente(self, id_cliente):
        if id_cliente <= 0: raise ValueError("Cliente inválido")
        self.__id_cliente = id_cliente

    def set_nota(self, nota):
        if nota < 1 or nota > 5: raise ValueError("A nota deve ser entre 1 e 5")
        self.__nota = nota

    def set_comentario(self, comentario):
        if comentario == "": raise ValueError("Comentário não pode ser vazio")
        self.__comentario = comentario

    def __str__(self):
        return f"{self.__id} - Nota: {self.__nota}/5 - {self.__comentario}"

    def to_json(self):
        return {
            "id": self.__id,
            "id_produto": self.__id_produto,
            "id_cliente": self.__id_cliente,
            "nota": self.__nota,
            "comentario": self.__comentario
        }

class AvaliacaoDAO(DAO):
    objetos = []

    @classmethod
    def abrir(cls):
        cls.objetos = []
        try:
            with open("avaliacoes.json", mode="r") as arquivo:
                list_dic = json.load(arquivo)
                for dic in list_dic:
                    obj = Avaliacao(dic["id"], dic["id_produto"], dic["id_cliente"], dic["nota"], dic["comentario"])
                    cls.objetos.append(obj)
        except FileNotFoundError:
            pass

    @classmethod
    def salvar(cls):
        with open("avaliacoes.json", mode="w") as arquivo:
            json.dump(cls.objetos, arquivo, default=Avaliacao.to_json)