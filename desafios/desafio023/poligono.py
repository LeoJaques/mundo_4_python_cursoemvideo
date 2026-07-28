from abc import ABC, abstractmethod

class Poligono(ABC):
    def __init__(self, qtd_lados: int):
        self.qtd_lados = qtd_lados

    @abstractmethod
    def perimetro(self):
        pass

    @abstractmethod
    def area(self):
        pass

class Quadrado(Poligono):
    def __init__(self, tamanho_lado: int|float):
        super().__init__(4)
        self.tamanho_lado = tamanho_lado

    def perimetro(self):
        return self.qtd_lados * self.tamanho_lado

    def area(self):
        return self.tamanho_lado ** 2

class Circulo(Poligono):
    def __init__(self, lado):
        super().__init__(0)
        self.tamanho_do_raio = lado

    def perimetro(self):
        return 2 * 3.14 * self.tamanho_do_raio

    def area(self):
        return 3.14 * self.tamanho_do_raio ** 2