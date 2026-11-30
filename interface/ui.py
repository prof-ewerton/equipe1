from services.astronautas_service import (
    create as create_astronauta,
    read_all,
    read_by_id,
    update,
    delete
)

from services.galaxia_service import create as create_galaxia
from services.planeta_service import delete as delete_id_galaxia
from services.planeta_service import delete as delete_lote
from services.planeta_service import create as create_planeta


class Ui:

    def show(self):

        while True:

            print("\n===== UNIVERSO =====")
            print("1 - Cadastrar astronauta")
            print("2 - Cadastrar galaxia")
            print("3 - Cadastrar planeta")
            print("4 - Deletar em lote")
            print("0 - Sair")

            opcao = input("Escolha uma opção: ")

            if opcao == "1":
                self.cadastrar_astronauta()

            elif opcao == "2":
                self.cadastrar_galaxia()

            elif opcao == "3":
                self.cadastrar_planeta()

            elif opcao == "0":
                print("Encerrando...")
                break

            else:
                print("Opção inválida!")

    # CREATE ASTRONAUTA
    def cadastrar_astronauta(self):

        print("\n===== CADASTRAR ASTRONAUTA =====")

        nome = input("Nome: ")
        idade = input("Idade: ")
        emMissao = input("Em missão? (s/n): ").lower()
        especialidade = input(
            "Especialidade (luas, planetas, cometas): "
        )

        emMissao = emMissao == "s"

        try:
            astronauta_id = create_astronauta(
                nome, idade, emMissao, especialidade
            )

            print(
                f"Astronauta cadastrado com sucesso! ID: {astronauta_id}"
            )

        except ValueError as erro:
            print(f"Erro: {erro}")

    # CREATE GALAXIA
    def cadastrar_galaxia(self):

        print("\n===== CADASTRAR GALÁXIA =====")

        nome = input("Nome: ")
        qtdEstela = input("Quantidade de estrelas: ")
        tipo = input("Tipo: ")
        habitavel = input("Habitável? (s/n): ").lower()

        habitavel = habitavel == "s"

        try:
            galaxia_id = create_galaxia(
                nome, qtdEstela, tipo, habitavel
            )

            print(
                f"Galáxia cadastrada com sucesso! ID: {galaxia_id}"
            )

        except ValueError as erro:
            print(f"Erro: {erro}")
    
    def deletar_galaxia(self):
        print("\n===== DELETAR GALÁXIA =====")
        
        galaxia_id = input("ID da galáxia para deletar: ")
        deletou = galaxia_service.delete_id_galaxia(galaxia_id)
        if deletou:
            print("Galáxia deletada com sucesso.")
        else:
            print("Galáxia não encontrada.")
            
    def deletar_galaxia_lote(self):
        print("\n===== DELETAR LOTE =====")
        
        galaxia_id = input("ID da galáxia para deletar: ")
        galaxia_qtdEstrela = input("Quanridade de estrelas para deletar: ")
        deletar_id = galaxia_service.delete_lote(galaxia_id)
        deletar_qtdEstrela = galaxia_service.delete_lote(galaxia_qtdEstrela)
        deletar_tipo = galaxia_service.delete_lote(galaxia_tipo)
        deletar_habitavel = galaxia_service.delete_lote(galaxia_habitavel)
        
        if deletar_id:
            print("Galáxia deletada com sucesso.")
        elif deletar_qtdEstrela:
            print("Estrelas deletadas com sucesso.")
        elif deletar_tipo:
            print("Tipos deletados com sucesso.")
        elif deletar_habitavel:
            print("Habitável deletado com sucesso.")
        else:
            print("Galáxia não encontrada.")
    
    # CREATE PLANETA
    def cadastrar_planeta(self):

        print("\n===== CADASTRAR PLANETA =====")

        nome = input("Nome: ")
        qtdLuas = input("Quantidade de luas: ")
        tipo = input("Tipo: ")
        habitavel = input("Habitável? (s/n): ").lower()

        habitavel = habitavel == "s"

        try:
            planeta_id = create_planeta(
                nome, qtdLuas, tipo, habitavel
            )

            print(
                f"Planeta cadastrado com sucesso! ID: {planeta_id}"
            )

        except ValueError as erro:
            print(f"Erro: {erro}")


if __name__ == "__main__":
    ui = Ui()
    ui.show()
