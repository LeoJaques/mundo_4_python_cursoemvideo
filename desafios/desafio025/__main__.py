from rich.table import Table
from rich.console import Console

from desafios.desafio025.frete import Moto, Caminhao, Drone


def main():

    viagem = [Moto(50), Caminhao(260), Drone(8)]
    tabela = Table(title="Tabela de fretes")
    tabela.add_column("Distância", style="white on black bold")
    tabela.add_column("Tipo", width=10, style="cyan on magenta bold")
    tabela.add_column("Frete", justify="right",style="green on black bold")
    for item in viagem:
        tabela.add_row(f"{item.distancia}Km", f"{type(item).__name__}", f"{item.calc_frete()}")
    console = Console()
    console.print(tabela)

if __name__ == "__main__":
    main()