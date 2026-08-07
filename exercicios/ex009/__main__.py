from exercicios.ex009.ex009 import Avaliacao
from rich import inspect, print

def main():
    av1 = Avaliacao('Leonardo', 'Estrutura de dados')
    av1.set_nota(-8.75)
    print(f'[bold green]{av1.get_nota()}[/]')
    inspect(av1)


if __name__ == "__main__":
    main()