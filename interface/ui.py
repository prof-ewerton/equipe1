
from services.astronautas_service import (create as create_astronauta, read_all, read_by_id)
from services.galaxia_service import (create as create_galaxia, delete_id_galaxia, delete_lote)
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
            print("6 - Listar planetas")
            print("7 - Pesquisar planeta por ID")
            print("8 - Deletar galaxia")
            print("9 - Deletar por lote")
            print("0 - Sair")

            opcao = input("Escolha uma opção: ")

            if opcao == "1":
                self.cadastrar_astronauta()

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

            elif opcao == "6":
                self.listar_planetas()

            elif opcao == "7":
                self.consultar_planeta()
            
            elif opcao == "8":
                self.deletar_galaxia()()

            elif opcao == "9":
                self.deletar_lote()()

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

        try:
            astronauta_id = create_astronauta(
                nome, idade, emMissao, especialidade
            )

            print(
                f"Astronauta cadastrado com sucesso! ID: {astronauta_id}"
            )

        except ValueError as erro:
            print(f"Erro: {erro}")

    # READ ALL ASTRONAUTAS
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

    # READ BY ID ASTRONAUTA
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

        try:
            planeta_id = create_planeta(
                nome, qtdLuas, tipo, habitavel
            )

            print(
                f"Planeta cadastrado com sucesso! ID: {planeta_id}"
            )

        except ValueError as erro:
            print(f"Erro: {erro}")

    # READ ALL PLANETAS
    def listar_planetas(self):

        print("\n===== LISTA DE PLANETAS =====")

        planetas = read_all_planetas()

        if not planetas:
            print("Nenhum planeta cadastrado.")
            return

        for planeta in planetas:

            habitavel = "Sim" if planeta.habitavel else "Não"

            print("-------------------------")
            print(f"ID: {planeta.id}")
            print(f"Nome: {planeta.nome}")
            print(f"Quantidade de luas: {planeta.qtdLuas}")
            print(f"Tipo: {planeta.tipo}")
            print(f"Habitável: {habitavel}")

    # READ BY ID PLANETA
    def consultar_planeta(self):

        print("\n===== CONSULTAR PLANETA =====")

        try:
            planeta_id = int(input("Digite o ID: "))

            planeta = read_planeta_by_id(planeta_id)

            if planeta is None:
                print("Planeta não encontrado.")
                return

            print(f"ID: {planeta.id}")
            print(f"Nome: {planeta.nome}")
            print(f"Quantidade de luas: {planeta.qtdLuas}")
            print(f"Tipo: {planeta.tipo}")
            print(
                f"Habitável: {'Sim' if planeta.habitavel else 'Não'}"
            )

        except ValueError as erro:
            print(f"Erro: {erro}")


if __name__ == "__main__":
    ui = Ui()
    ui.show()
<<<<<<< HEAD
>>>>>>> ediene/feature/rf03-excluir-registro
=======
    

>>>>>>> 44578cb81a98cf120ffad91e2c058f60fcf21968
=======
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
>>>>>>> ediene/feature/rf04-excluisao-lote
