class Frete:
    def __init__(self, d, p):
        self.__distancia = d
        self.__peso = p

    def get_distancia(self): return self.__distancia
    def get_peso(self): return self.__peso

    def valor_frete(self):
        return 0.01 * self.__peso * self.__distancia

    def __str__(self):
        return f"Frete - Distância: {self.__distancia} km, Peso: {self.__peso} kg, Valor: R$ {self.valor_frete():.2f}"

class FreteExpresso(Frete):
    def __init__(self, d, p, s):
        super().__init__(d, p)
        self.__seguro = s

    def valor_frete(self):
        return super().valor_frete() * 2 + self.__seguro * 0.01

    def __str__(self):
        return f"Frete Expresso - Distância: {self.get_distancia()} km, Peso: {self.get_peso()} kg, Seguro: R$ {self.__seguro:.2f}, Valor: R$ {self.valor_frete():.2f}"

f1 = Frete(100, 10)
f2 = FreteExpresso(100, 10, 500)
print(f1)
print(f2)
