from funcionarios import *
from rich import inspect, print

def main():
    f1 = Funcionario_Mensalista("Amanda", 9500)
    f1.calc_sal()
    #inspect(f1)
    print(f1.analisar_sal())
    f2 = Funcionario_Horista("Maria", 12, 200)
    f2.calc_sal()
    print(f2.analisar_sal())


if __name__ == "__main__":
    main()