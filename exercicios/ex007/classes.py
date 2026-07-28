from abc import ABC, abstractmethod

class Pessoa(ABC):
    def __init__(self, nome="", idade=0):
        self.nome: str = nome
        self.idade: int = idade

    def fazer_aniversario(self):
        self.idade += 1

    @abstractmethod
    def estudar(self):
        pass


class Aluno(Pessoa):
    def __init__(self, nome, idade, curso, turma):
        super().__init__(nome, idade)
        self.curso: str = curso
        self.turma: str = turma

    def fazer_matricula(self):
        print(f"O aluno {self.nome} foi matriculado")

    def estudar(self):
        # O aluno estuda focado no curso e testando código
        print(f"O aluno {self.nome} está revisando o material de {self.curso} e testando novos scripts.")


class Professor(Pessoa):
    def __init__(self, nome, idade, especialidade, nivel):
        super().__init__(nome, idade)
        self.especialidade = especialidade
        self.nivel = nivel

    def dar_aula(self):
        print(f"O professor {self.nome} iniciou a aula de {self.especialidade}")

    def estudar(self):
        # O professor estuda para se atualizar na sua especialidade
        print(f"O professor {self.nome} está pesquisando novas ferramentas de {self.especialidade} para preparar a próxima aula.")


class Funcionario(Pessoa):
    def __init__(self, nome, idade, cargo, setor):
        super().__init__(nome, idade)
        self.cargo = cargo
        self.setor = setor

    def bater_ponto(self):
        print(f"O funcionário {self.nome} bateu o ponto")

    def estudar(self):
        # O funcionário estuda para capacitação corporativa ou automação de tarefas
        print(f"O funcionário {self.nome} está fazendo um curso de capacitação em automação para melhorar os processos do setor de {self.setor}.")