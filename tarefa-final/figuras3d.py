from abc import ABC, abstractmethod
import math

class Figura3D(ABC):
    @abstractmethod
    def get_volume(self):
        pass

class Esfera(Figura3D):
    def __init__(self, raio):
        self.__raio = raio

    def get_volume(self):
        return (4 / 3) * math.pi * (self.__raio ** 3)

    def __str__(self):
        return f"Esfera - Raio: {self.__raio}, Volume: {self.get_volume():.2f}"

class Cubo(Figura3D):
    def __init__(self, lado):
        self.__lado = lado

    def get_volume(self):
        return self.__lado ** 3

    def __str__(self):
        return f"Cubo - Lado: {self.__lado}, Volume: {self.get_volume():.2f}"

figuras = [Esfera(3), Cubo(4)]
for f in figuras:
    print(f)
