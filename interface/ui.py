class Ui:

    def __init__(self):

        self.MENU_OPTIONS = [
            (1, "Entity one", self.menu_entity_one),
            (2, "Cadastrar galáxia", self.cadastrar_galaxia)
        ]

    def show(self):
        while True:
            print("\n===== UNIVERSO  =====")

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
    
    #Função galaxia
    def cadastrar_galaxia(self):
        print("\n===== CADASTRAR GALÁXIA =====")

        nome = input("Nome: ")
        qtdEstrela = input("Quantidade de estrelas: ")

        habitavel = input("Habitável? (s/n): ")

        tipo = input(
            "Tipo (gasosa, luminosa, terrosa): "
        )
            
        try:
            galaxia_id = criar_galaxia(
                nome,
                qtdEstrela,
                tipo,
                habitavel
            )

            print(
                f"Galáxia cadastrada com sucesso! ID: {galaxia_id}"
            )

        except ValueError as erro:
            print(f"Erro: {erro}")
