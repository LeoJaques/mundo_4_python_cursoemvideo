from rich import print, inspect


class Funcionario:
    empresa = 'Ambar Energia'

    def __init__(self, nome, setor, cargo):
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def apresentacao(self):
        return f":handshake: Olá, sou [blue]{self.nome}[/] e sou {self.cargo} do setor de {self.setor} da empresa {self.__class__.empresa}"

c1 = Funcionario("Waldeman", "TI", "Programador")
print(c1.apresentacao())
#inspect(c1, methods=True)
c2 = Funcionario("Jose", "Regulação", "Assistente")
print(c2.apresentacao())