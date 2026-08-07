from exercicios.ex008.ex008 import ContaBancaria

def main():
    jose = ContaBancaria(1, 'Jose', 1500)
    jose.sacar(15000)
    jose.depositar(20000)
    jose.sacar(15000)

    print(jose)

if __name__ == '__main__':
    main()