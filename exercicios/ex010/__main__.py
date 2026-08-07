from rich import print
from exercicios.ex010.ex010 import Avaliacao

def main():
    av1 = Avaliacao('Leonardo', 'Estrutura de dados')
    av1.nota = 8.5
    print(f'{av1.nome} tirou {av1.nota} em {av1.disciplina}')
    # inspect(av1)

if __name__ == "__main__":
    main()