<<<<<<< HEAD
from services.astronautas_service import (create as create_astronauta, read_all, read_by_id)
from services.galaxia_service import (create as create_galaxia, delete_id_galaxia)
from services.planeta_service import create as create_planeta

class Ui:

    def show(self):

        while True:

            print("\n===== UNIVERSO =====")
            print("1 - Cadastrar astronauta")
            print("2 - Cadastrar galaxia")
            print("3 - Cadastrar planeta")
            print("4 - Listar astronautas")
            print("5 - Pesquisar astronauta por id")
            print("6 - Deletar galaxia")
            print("0 - Sair")

            opcao = input("Escolha uma opção: ")

            if opcao == "1":
                self.cadastrar_astronauta()
                
            #possui dois opcao 2 de galaxia (ediene)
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
                    

            elif opcao == "2":
                self.cadastrar_galaxia()

            elif opcao == "3":
                self.cadastrar_planeta()
                
            elif opcao == "4":
                self.listar_astronautas()
            
            elif opcao == "5":
                self.consultar_astronauta()
            
            elif opcao == "6":
                self.consultar_astronauta()
                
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
        deletou = galaxia_service.delete(galaxia_id)
        if deletou:
            print("Galáxia deletada com sucesso.")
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
>>>>>>> ediene/feature/rf03-excluir-registro
