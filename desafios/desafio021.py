"""
Crie a classe Caneta, que simule o funcionamento de uma caneta colorida, podendo escrever frases na cor relativa
"""
from rich import print
class Caneta:
    tampada = True

    def __init__(self, cor = 'azul'):
        self.cor = cor.lower()

    def destampar(self):
        if self.tampada:
            self.tampada = False

    def tampar(self):
        if not self.tampada:
            self.tampada = True

    def escrever(self, texto):
        if not self.tampada:
            print(f'[{self.definir_cor()}]{texto}[/]')
        else:
            print(f":prohibited: A [{self.definir_cor()}]caneta[/] está tampada")

    def definir_cor(self):
        cores = {'azul': 'blue',
                 'verde': 'green',
                 'vermelho': 'red',
                 'amarelo': 'yellow'}

        return cores[self.cor]

    def quebrar_linha(self, linhas=1):
        print("\n"*linhas)

c1 = Caneta("vermelho")
c2 = Caneta("amarelo")
c3 = Caneta("Azul")
#c1.destampar()
#c2.destampar()
#c3.destampar()
c1.escrever("Opa")
c2.escrever("Famenfo")
c3.escrever("Incrivel")

