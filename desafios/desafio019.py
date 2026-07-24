"""
Crie a classe Livro, que vai simular a passagem de páginas de uma livro
considerando também se o usuário chegou ao fim da leitura
"""
from time import sleep

from rich import print

class Livro:
    pagina = 1

    def __init__(self, titulo, paginas):
        self.titulo = titulo
        self.paginas = paginas

        print(f":book: [blue]Você acabou  de abrir o livro '[red]{self.titulo}[/red]' que tem [green]{self.paginas} páginas[/green] no total. Você agora está na [yellow]página {self.pagina}[/yellow][/blue]")

    def avancar_pagina(self, quant=1):
        quant_pag_avancadas = 0
        for _ in range(quant):
            self.pagina += 1
            print(f'Pág{self.pagina} :arrow_forward:', end=' ')
            sleep(0.3)
            quant_pag_avancadas += 1
            if self.fim_do_livro():
                break
        print(f"[blue]Você avançou {quant_pag_avancadas} páginas e agora está na [/][yellow]página {self.pagina}[/]")
        if self.fim_do_livro():
            print(f'[red]:closed_book:Você chegou ao final do livro {self.titulo}[/red]')

    def fim_do_livro(self):
        return True if self.pagina == self.paginas else False

    def __str__(self):
        return f'{self.titulo} na página {self.pagina}'

l1 = Livro('10 coisas que aprendi', 20)
l1.avancar_pagina(5)
l1.avancar_pagina(10)
l1.avancar_pagina(100)
