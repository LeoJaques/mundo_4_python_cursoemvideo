from rich import print
class Avaliacao:

    def __init__(self, nome, disciplina, nota = 0):
        self.nome = nome
        self.disciplina = disciplina
        self._nota = nota

    #Métodos Acessores
    def get_nota(self): #GETTER
        return self._nota

    def set_nota(self, valor): #SETTER
        if 0 <= valor <= 10:
            self._nota = valor
        else:
            print(f'[bold red upper]Nota inválida[/]')