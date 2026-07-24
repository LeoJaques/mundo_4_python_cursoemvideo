"""
Crie uma classe Churrasco, onde seja possível informar,
quantas pessoas vão participar e monstra a quantidade de carne que deve ser comprado,
o custo total do churrasco e o preço por pessoa

CONSIDERE:
Consumo padrão: 400g por pessoa
Preço: R$ 82,40 /kg
"""
from rich.panel import Panel
from rich import print


class Churrasco:

    preco_carne = 82.40
    qtd_por_pessoa = 400  # em gramas

    def __init__(self, titulo, quantidade):
        self.titulo = titulo
        self.quantidade = quantidade

    def calcular_consumo(self) -> float:
        return self.qtd_por_pessoa / 1000

    def calcular_total_carne_kg(self) -> float:
        return self.calcular_consumo() * self.quantidade

    def calular_preco_total(self) -> float:
        return self.calcular_total_carne_kg() * self.preco_carne

    def calcular_custo_por_pessoa(self) -> float:
        return self.calular_preco_total() / self.quantidade

    def analisar(self):

        # 2. Variáveis auxiliares de texto
        texto_convidado = 'convidados' if self.quantidade > 1 else 'convidado'

        # 3. Montagem do texto limpa (usando as variáveis calculadas)
        txt = f'Analisando [green]{self.titulo}[/] com [blue]{self.quantidade} {texto_convidado}[/]\n'
        txt += f'Cada participante comerá {self.calcular_consumo():.1f} kg e cada Kg custa R$ {self.preco_carne:.2f}\n'
        txt += f'Recomendo comprar [blue]{self.calcular_total_carne_kg():.1f} Kg[/] de carne\n'
        txt += f'O custo total será [green]R$ {self.calular_preco_total():.2f}[/]\n'
        txt += f'Cada pessoa pagará [yellow]R$ {self.calcular_custo_por_pessoa():.2f}[/] para participar'

        panel = Panel(txt, title=self.titulo)
        return panel


# Testes
churras1 = Churrasco('Polenta e Pó', 150)
print(churras1.analisar())