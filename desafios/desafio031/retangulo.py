class Retangulo:
    def __init__(self, base: int = 1, altura: int = 1):
        self.base = base
        self.altura = altura

    @property
    def medidas(self):
        txt = f'Base: {self.base}\n'
        txt += f'Altura: {self.altura}\n'
        txt += f'Area: {self.area}\n'
        return txt

    @property
    def area(self):
        return self.base * self.altura

    @property
    def base(self):
        return self._base

    @area.setter
    def area(self):
        raise PermissionError("O valor da área não pode ser configurado")

    @base.setter
    def base(self, valor):
        self._base = self.validar_numero_positivo(valor)

    @property
    def altura(self):
        return self._altura

    @altura.setter
    def altura(self, valor):
        self._altura = self.validar_numero_positivo(valor)

    def validar_numero_positivo(self, numero):
        if isinstance(numero, str):
            numero = numero.replace(',', '.').strip()

        try:
            valor = float(numero)

            if valor <= 0:
                raise ValueError(f"O valor '{numero}' é inválido. A medida deve ser maior que zero.")

            if valor.is_integer():
                return int(valor)

            return valor

        except (ValueError, TypeError):
            raise ValueError(f"Valor '{numero}' não é um número válido para a medida.")