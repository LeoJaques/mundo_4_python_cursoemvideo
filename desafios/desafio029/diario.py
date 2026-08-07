from rich import print

class Diario:
    def __init__(self, senha = "senhadoida"):
        self.__senha = senha.strip()
        self.__segredos = []

    def escrever(self, texto):
        if isinstance(texto, str) and len(texto) > 0:
            self.__segredos.append(texto.strip())


    def ler(self, senha = None):
        if senha != self.__senha:
            raise PermissionError('Senha incorreta!')
        else:
            print('[green]DIÁRIO LIBERADO[/]')
            for seg in self.__segredos:
                print(f'- {seg}')

    @property
    def senha(self):
        return PermissionError('Ninguem tem permissão para ver a senha')




