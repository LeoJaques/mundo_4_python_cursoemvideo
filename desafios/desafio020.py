"""
    Crie a classe Gamer, onde podemos cadastrar "nome", "nick" e os "jogos favoritos" de uma pessoa.
    Crie também um método que permita mostrar a ficha desse gamer
"""
from rich import print
from rich.panel import Panel

class Gamer:


    def __init__(self, nome, nick):
        self.nome =nome
        self.nick = nick
        self.jogos_favoritos = []

    def add_favoritos(self, jogo):
        self.jogos_favoritos.append(jogo)

    def ficha(self):
        conteudo = f"Nome real: [black on blue] {self.nome} [/]\n"
        conteudo += f"Jogos favoritos:\n"
        for i in sorted(self.jogos_favoritos):
            conteudo += f":video_game: [blue]{i}[/]\n"
        ficha = Panel(conteudo, title=f"Jogador <{self.nick}>", width=(42))
        return ficha


j1 = Gamer("Waldeman Alves", "wamengo")
j1.add_favoritos("God of War")
j1.add_favoritos("Murder Mystery")
j1.add_favoritos("Roblox")
print(j1.ficha())
j2 = Gamer("Rochele Julios Cris", "GokuAranha244gatinhaspiram")
j2.add_favoritos("Bob Sponja Simulator")
j2.add_favoritos("Mario Kart")
j2.add_favoritos("Goat Simulator")
print(j2.ficha())