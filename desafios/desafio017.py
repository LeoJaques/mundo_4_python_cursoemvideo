from rich import print
from rich.panel import Panel

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def etiqueta(self):
        conteudo = f"{self.nome.center(38)}"
        conteudo += f"{"-" * 38}\n"
        preco_formatado = f"R$ {self.preco:.2f}"
        conteudo += preco_formatado.center(38)
        painel = Panel(conteudo, title='Produto', width=42, border_style='green')

        return painel

p1 = Produto("Iphone 16e", 3500)
p2 = Produto("RTX 5090 TI", 9499.99)
print(p1.etiqueta())
print(p2.etiqueta())
