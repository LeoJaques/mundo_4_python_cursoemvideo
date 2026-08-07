from rich import inspect, print

from desafios.desafio029.diario import Diario


def main():
    d = Diario('senha')
    d.escrever('kkeai man')
    d.escrever('lorem ipsum')

    # inspect(d, methods=True, private=True)
    try:
        d.ler('senha')
    except Exception as e:
        print(f'[red]ERRO: {e}[/]')

if __name__ == '__main__':
    main()
