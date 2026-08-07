from rich import inspect

from desafios.desafio028.termostato import Termostato


def main():
    termo = Termostato()
    termo.temperatura = 22
    inspect(termo, private=True, methods=True)

if __name__ == '__main__':
    main()