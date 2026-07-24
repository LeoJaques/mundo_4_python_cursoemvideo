class ContaBancaria:
    def __init__(self, id, nome, saldo=0):
        self.id = id
        self.titular = nome
        self.saldo = saldo

    def sacar(self, valor):
        if valor <= self.saldo:
            self.saldo -= valor
            print(f"\033[32mSaque de {valor:,.2f} autorizado na conta {self.id}\033[m")
        else:
            print(f"\033[31mSaque de {valor:,.2f} recusado na conta {self.id}: Saldo insuficiente\033[m")

    def depositar(self, valor):
        self.saldo += valor
        print(f"\033[32mDepósito de {valor:,.2f} autorizado na conta {self.id}\033[m")

    def __str__(self):
        linha = "-" * 30
        titulo = "\033[33mInformações da conta:\033[m".center(40)
        dados = f"\033[34m-id = {self.id} \n-nome = {self.titular} \n-saldo = R${self.saldo:,.2f}\033[m"

        return f"{linha}\n{titulo}\n{linha}\n{dados}"
jose = ContaBancaria(1, 'Jose', 1500)
jose.sacar(15000)
jose.depositar(20000)
jose.sacar(15000)

print(jose)