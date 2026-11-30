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
            print("4 - Listar astronautas")
            print("5 - Pesquisar astronauta por id")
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
                    
            elif opcao == "4":
                self.listar_astronautas()

            elif opcao == "5":
                self.consultar_astronauta()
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

    # READ ALL
    def listar_astronautas(self):

        print("\n===== LISTA DE ASTRONAUTAS =====")

        astronautas = read_all()

        if not astronautas:
            print("Nenhum astronauta cadastrado.")
            return

        for astronauta in astronautas:

            missao = "Sim" if astronauta.emMissao else "Não"

            print("-------------------------")
            print(f"ID: {astronauta.id}")
            print(f"Nome: {astronauta.nome}")
            print(f"Idade: {astronauta.idade}")
            print(f"Em missão: {missao}")
            print(f"Especialidade: {astronauta.especialidade}")

    # READ BY ID
    def consultar_astronauta(self):

        print("\n===== CONSULTAR ASTRONAUTA =====")

        try:
            astronauta_id = int(input("Digite o ID: "))

            astronauta = read_by_id(astronauta_id)

            if astronauta is None:
                print("Astronauta não encontrado.")
                return

            print(f"ID: {astronauta.id}")
            print(f"Nome: {astronauta.nome}")
            print(f"Idade: {astronauta.idade}")
            print(
                f"Em missão: {'Sim' if astronauta.emMissao else 'Não'}"
            )
            print(f"Especialidade: {astronauta.especialidade}")

        except ValueError as erro:
            print(f"Erro: {erro}")
