from abc import ABC, abstractmethod

from rich.panel import Panel


class Funcionario(ABC):
    salario_minimo = 1612
    inss = 7.5 / 100

    def __init__(self, nome):
        self.nome = nome
        self.salario_bruto = 0
        self.salario = 0

    @abstractmethod
    def calc_sal(self):
        pass

    def analisar_sal(self):
        conteudo =f"O salário de [blue]{self.nome}[/] ([magenta]{self.__class__.__name__}[/]) é de [green]R$ {self.salario:.2f}[/] e corresponde a [yellow]{(self.salario / self.__class__.salario_minimo):.1f} salários mínimos[/]"

        panel = Panel(conteudo, title='Análise de Salário', width=50)
        return panel

    def calcular_taxa_inss(self):
        return self.salario_bruto * self.inss


class Funcionario_Horista(Funcionario):
    def __init__(self, nome, valor_hora, horas_trabalhadas):
        super().__init__(nome)
        self.valor_hora = valor_hora
        self.horas_trabalhadas = horas_trabalhadas

    def calc_sal(self):
        self.salario_bruto = self.valor_hora*self.horas_trabalhadas
        self.salario = self.salario_bruto - self.calcular_taxa_inss()

        return f"RS {self.salario:.2f}"

class Funcionario_Mensalista(Funcionario):
    def __init__(self, nome, salario_bruto):
        super().__init__(nome)
        self.salario_bruto = salario_bruto

    def calc_sal(self):
        self.salario = self.salario_bruto - self.calcular_taxa_inss()
        return f"RS {self.salario:.2f}"

