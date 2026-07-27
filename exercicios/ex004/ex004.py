from rich import inspect


class Pessoa:
    def __init__(self, nome="", idade=0):
        self.nome: str = nome
        self.idade: int = idade

    def fazer_aniversario(self):
        self.idade += 1


class Aluno(Pessoa):
    def __init__(self, nome, idade, curso, turma):
        super().__init__(nome, idade)
        self.curso: str = curso
        self.turma: str = turma

    def fazer_matricula(self):
        print(f"O aluno {self.nome} foi matrículado")


class Professor(Pessoa):
    def __init__(self, nome, idade, especialidade, nivel):
        super().__init__(nome, idade)
        self.especialidade = especialidade
        self.nivel = nivel

    def dar_aula(self):
        print(f"O professor {self.nome} iniciou a aula de {self.especialidade}")


class Funcionario(Pessoa):
    def __init__(self, nome, idade, cargo, setor):
        super().__init__(nome, idade)
        self.cargo = cargo
        self.setor = setor

    def bater_ponto(self):
        print(f"O funcionário {self.nome} bateu o ponto ")

al1 = Aluno('Aluno 1', 15, 'Infomatica', 'T67')
inspect(al1, methods=True)

p1 = Professor('Professor 1', 26, 'Infomatica', 'T67')
p1.fazer_aniversario()
inspect(p1, methods=True)