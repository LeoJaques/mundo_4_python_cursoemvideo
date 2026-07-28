from rich import inspect
from classes import *

def main():
    al1 = Aluno('Aluno 1', 15, 'Infomatica', 'T67')
    inspect(al1, methods=True)

    p1 = Professor('Professor 1', 26, 'Infomatica', 'T67')
    p1.fazer_aniversario()
    inspect(p1, methods=True)

    f1 = Funcionario("Paulo", 30, "Programador/professor", "Administração")
    f1.fazer_aniversario()
    f1.bater_ponto()
    inspect(f1, methods=True)

    al1.estudar()
    p1.estudar()
    f1.estudar()

if __name__ == "__main__":
    main()