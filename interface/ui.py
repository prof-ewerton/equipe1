from services.astronautas_service import (
    create,
    read_all,
    read_by_id,
    update,
    delete
)

class Ui:

    def show(self):

        while True:

            print("\n===== UNIVERSO =====")
            print("1 - Cadastrar astronauta")
            print("2 - Cadastrar galaxia")
            print("0 - Sair")

            opcao = input("Escolha uma opção: ")

            if opcao == "1":
                self.cadastrar_astronauta()
                
            elif option == "2":
                def create(self):    
                    nome = input("Nome: ")
                    qtdEstela = input("Quantidade estrela: ")
                    tipo = input("Tipo: ")
                    habitavel = input("Habitável? (s/n): ")
                    
                try:
                    galaxia_id = self.service.create(nome, qtdEstela, tipo, habitavel)
                    print(f"Cadastrado com ID {galaxia_id}.")
                except ValueError as erro:
                    print(f"Erro: {erro}")

            else:
                print("Opção inválida!")
    # CREATE
    def cadastrar_astronauta(self):

        print("\n===== CADASTRAR ASTRONAUTA =====")

        nome = input("Nome: ")
        idade = input("Idade: ")
        emMissao = input("Em missão? (s/n): ").lower()
        especialidade = input(
            "Especialidade (luas, planetas, cometas): "
        )

        try:
            print(
                f"Astronauta cadastrado com sucesso! ID: {astronauta_id}"
            )

        except ValueError as erro:
            print(f"Erro: {erro}")
