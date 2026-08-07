

class Termostato:

    def __init__(self):
        self.__temperatura = 24

    @property
    def temperatura(self):
        return self.__temperatura

    @temperatura.setter
    def temperatura(self, temperatura):
        temp_max = 30
        temp_min = 16
        if temperatura % 0.5 == 0:

            if temperatura < temp_min:
                self.__temperatura = temp_min
                return
            elif temperatura > temp_max:
                self.__temperatura = temp_max
            else:
                self.__temperatura = temperatura
        else:
            raise ValueError(f"Temperatura de {temperatura}{chr(176)}C é inválida!")

    @temperatura.getter
    def ftemperatura(self):
        return f'{self.__temperatura}{chr(176)}C'
