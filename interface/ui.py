from services.astronautas_service import create as create_astronauta
from services.galaxia_service import create as create_galaxia
from services.planeta_service import create as create_planeta


class Ui:

    def __init__(self):

        self.MENU_OPTIONS = [
            (1, "Astronautas", self.menu_entity_one),
            (2, "Planetas", self.menu_planeta),
        ]

    def show(self):
        while True:
            print("\n===== Universo =====")

            for number, description, action in self.MENU_OPTIONS:
                print(f"{number} - {description}")

            print("0 - Sair")

            option = input("Escolha uma opção: ")

            if option == "0":
                print("Encerrando...")
                break

            selected = False

            for item in self.MENU_OPTIONS:
                if str(item[0]) == option:
                    item[2]()
                    selected = True
                    break

            if not selected:
                print("Opção inválida. Tente novamente.")

    def menu_entity_one(self):
        print("\n===== Astronautas e Galáxias =====")
        print("0 - Voltar")
        print("1 - Cadastrar astronauta")
        print("2 - Cadastrar galáxia")

        option = input("Escolha uma opção: ")

        if option == "0":
            return

        elif option == "1":
            nome = input("Nome: ")
            idade = input("Idade: ")
            emMissao = input("Em missão: ")
            especialidade = input("Especialidade: ")

            try:
                astronauta_id = create_astronauta(
                    nome, idade, emMissao, especialidade
                )
                print(f"Cadastrado realizado com ID {astronauta_id}.")

            except ValueError as erro:
                print(f"Erro: {erro}")

        elif option == "2":
            nome = input("Nome: ")
            qtdEstela = input("Quantidade de estrelas: ")
            tipo = input("Tipo: ")
            habitavel = input("Habitável? (s/n): ")

            try:
                galaxia_id = create_galaxia(
                    nome, qtdEstela, tipo, habitavel
                )
                print(f"Cadastrado com ID {galaxia_id}.")

            except ValueError as erro:
                print(f"Erro: {erro}")

    def menu_planeta(self):
        print("\n===== Planetas =====")
        print("0 - Voltar")
        print("1 - Cadastrar planeta")

        option = input("Escolha uma opção: ")

        if option == "0":
            return

        elif option == "1":
            nome = input("Nome: ")
            qtdLuas = input("Quantidade de luas: ")
            tipo = input("Tipo: ")
            habitavel = input("Habitável? (s/n): ")

            habitavel = habitavel.lower() == "s"

            try:
                planeta_id = create_planeta(
                    nome, qtdLuas, tipo, habitavel
                )

                print(f"Planeta cadastrado com ID {planeta_id}.")

            except ValueError as erro:
                print(f"Erro: {erro}")