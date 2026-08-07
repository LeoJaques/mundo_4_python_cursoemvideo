import hashlib



class Credencial:
    def __init__(self):
        self.__senha = ''

    @property
    def senha(self):
        return self.__senha

    @senha.setter
    def senha(self, senha):
        hash_pwd = hashlib.sha256(senha.encode('utf8')).hexdigest()
        self.__senha = hash_pwd

    def validar(self, senha):
        hash_pwd = hashlib.sha256(senha.encode('utf8')).hexdigest()
        if hash_pwd != self.__senha:
            raise PermissionError('Senha incorreta')
        else:
            return "Login efetuado com sucesso!"