from abc import ABC, abstractmethod


class Transporte(ABC):
    def __init__(self, distancia, frete):
        self.distancia = distancia
        self.frete = frete

    @abstractmethod
    def calc_frete(self):
        return f" R$ {self.distancia * self.frete:.2f}"

class Moto(Transporte):
    valor_por_km = 2.49
    def __init__(self, distancia):
        super().__init__(distancia, self.__class__.valor_por_km)

    def calc_frete(self):
        return super().calc_frete()

class Caminhao(Transporte):
    valor_por_km = 9.99
    dist_min = 50
    def __init__(self, distancia):
        super().__init__(distancia, self.__class__.valor_por_km)

    def calc_frete(self):
        if self.distancia < self.__class__.dist_min:
            return f"O raio mínimo para a entrega de caminhão é de {self.__class__.dist_min}KM"
        else:
            return super().calc_frete()

class Drone(Transporte):
    valor_por_km = 4.99
    dist_max = 10

    def __init__(self, distancia):
        super().__init__(distancia, self.__class__.valor_por_km)

    def calc_frete(self):
        if self.distancia >= self.__class__.dist_max:
            return f"O ráio máximo para a entrega de Drone é de {self.__class__.dist_max}KM"
        else:
            return super().calc_frete()