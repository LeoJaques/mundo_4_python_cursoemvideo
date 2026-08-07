from credenciais import Credencial
from rich import print

def main():
    credencial = Credencial()
    credencial.senha = input('Digite sua senha: ')
    print(credencial.senha)

    try:
        print(f'[green bold]{credencial.validar('Teste')}[/]')
    except Exception as e:
        print(f'[red bold]{e}[/]')


if __name__ == '__main__':
    main()