from datetime import date

class Aluno:
    """
        Representa um aluno e fornece funcionalidades baseadas em sua data de nascimento.

        Attributes:
            nome (str): O nome do aluno.
            nascimento (str): A data de nascimento do aluno no formato ISO (YYYY-MM-DD).
        """
    def __init__(self, nome, nascimento):
        self.nome = nome
        self.nascimento = nascimento

    def get_idade(self):
        data_de_nascimento = date.fromisoformat(self.nascimento).year
        hoje = date.today().year
        idade = hoje - data_de_nascimento
        if self.get_dias_para_aniversario() > 0:
            idade -= 1
        return idade

    def get_dias_para_aniversario(self):

        data_de_nascimento = date.fromisoformat(self.nascimento)
        hoje = date.today()

        aniversario_corrente = data_de_nascimento.replace(year=hoje.year)

        dias_para_aniversario = (aniversario_corrente - hoje).days
        return  dias_para_aniversario

    def conferir_aniversario(self):
        if self.get_dias_para_aniversario() == 0:
            return f'Feliz Aniversário, parabens pelos seus {self.get_idade()} anos'
        elif self.get_dias_para_aniversario() > 0:
            return f'Faltam {self.get_dias_para_aniversario()} dia(s) para seu aniversário'
        else:
            return f'Seu aniversário foi há {self.get_dias_para_aniversario() * -1} dia(s)'

    def __str__(self):
        return f'Olá {self.nome}, você tem {self.get_idade()} anos.'

    def __getstate__(self):
        return f"Estado: nome = {self.nome}; idade = {self.get_idade()}"

paulo = Aluno('Paulo', '1986-01-07')
brunna = Aluno('Brunna', '2000-07-22')
jose = Aluno('Jose', '2006-07-23')

print(paulo.conferir_aniversario())
print(brunna.conferir_aniversario())
print(jose.conferir_aniversario())

print(paulo.__getstate__())
print(brunna.__getstate__())
print(jose.__getstate__())

print(Aluno.__doc__)