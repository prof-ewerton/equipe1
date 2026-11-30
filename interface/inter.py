//astronautas_service.py

from entities.astronauta import Astronauta
from database.connection import get_connection


# CREATE - Cadastrar astronauta
def create(nome, idade, emMissao, especialidade):

    if not nome.strip():
        raise ValueError("Nome obrigatório.")

    try:
        idade = int(idade)
    except (ValueError, TypeError):
        raise ValueError("Idade deve ser um número inteiro.")

    if idade < 0:
        raise ValueError("Idade não pode ser negativa.")

    if emMissao not in ("s", "n"):
        raise ValueError("Em missão deve ser s ou n.")

    emMissao = emMissao == "s"

    especialidades = ["luas", "planetas", "cometas"]

    if especialidade not in especialidades:
        raise ValueError(
            "Especialidade inválida. Use: luas, planetas ou cometas."
        )

    astronauta = Astronauta(
        None,
        nome.strip(),
        idade,
        emMissao,
        especialidade
    )

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO astronautas
            (nome, idade, emMissao, especialidade)
            VALUES (?, ?, ?, ?)
        """, (
            astronauta.nome,
            astronauta.idade,
            astronauta.emMissao,
            astronauta.especialidade
        ))

        connection.commit()
        return cursor.lastrowid

    finally:
        connection.close()


# READ - Listar todos os astronautas
def read_all():

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, nome, idade, emMissao, especialidade
            FROM astronautas
        """)

        resultados = cursor.fetchall()

        astronautas = []

        for item in resultados:
            astronauta = Astronauta(
                item[0],
                item[1],
                item[2],
                bool(item[3]),
                item[4]
            )

            astronautas.append(astronauta)

        return astronautas

    finally:
        connection.close()


# READ - Buscar astronauta por ID
def read_by_id(astronauta_id):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, nome, idade, emMissao, especialidade
            FROM astronautas
            WHERE id = ?
        """, (astronauta_id,))

        item = cursor.fetchone()

        if item is None:
            return None

        return Astronauta(
            item[0],
            item[1],
            item[2],
            bool(item[3]),
            item[4]
        )

    finally:
        connection.close()


# UPDATE - Atualizar astronauta
def update(astronauta_id, nome, idade, emMissao, especialidade):

    if not nome.strip():
        raise ValueError("Nome obrigatório.")

    try:
        idade = int(idade)
    except (ValueError, TypeError):
        raise ValueError("Idade deve ser um número inteiro.")

    if idade < 0:
        raise ValueError("Idade não pode ser negativa.")

    if emMissao not in ("s", "n"):
        raise ValueError("Em missão deve ser s ou n.")

    emMissao = emMissao == "s"

    especialidades = ["luas", "planetas", "cometas"]

    if especialidade not in especialidades:
        raise ValueError("Especialidade inválida.")

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE astronautas
            SET nome = ?,
                idade = ?,
                emMissao = ?,
                especialidade = ?
            WHERE id = ?
        """, (
            nome.strip(),
            idade,
            emMissao,
            especialidade,
            astronauta_id
        ))

        connection.commit()

        if cursor.rowcount == 0:
            raise ValueError("Astronauta não encontrado.")

        return True

    finally:
        connection.close()


# DELETE - Excluir astronauta
def delete(astronauta_id):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM astronautas
            WHERE id = ?
        """, (astronauta_id,))

        connection.commit()

        if cursor.rowcount == 0:
            raise ValueError("Astronauta não encontrado.")

        return True

    finally:
        connection.close()
        
        

//install

from database.connection import get_connection


def install():

    connection = get_connection()

    try:
        cursor = connection.cursor()

        # Apaga a tabela anterior
        cursor.execute("DROP TABLE IF EXISTS astronautas")

        # Cria novamente a tabela
        cursor.execute("""
            CREATE TABLE astronautas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                idade INTEGER NOT NULL,
                emMissao BOOLEAN NOT NULL,
                especialidade TEXT NOT NULL
            )
        """)

        # Cinco astronautas iniciais
        astronautas_iniciais = [
            ("Natalia", 19, True, "luas"),
            ("Ediene", 22, False, "planetas"),
            ("Jamili", 21, True, "cometas"),
            ("Lucas", 20, False, "luas"),
            ("Felipe", 21, True, "planetas")
        ]

        # Insere os registros
        cursor.executemany("""
            INSERT INTO astronautas
            (nome, idade, emMissao, especialidade)
            VALUES (?, ?, ?, ?)
        """, astronautas_iniciais)

        connection.commit()

        print("Banco instalado com sucesso!")
        print("5 astronautas cadastrados.")

    except Exception as erro:
        connection.rollback()
        print(f"Erro ao instalar banco: {erro}")

    finally:
        connection.close()


if __name__ == "__main__":
    install()
    
    
//ui 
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
            print("2 - Listar astronautas")
            print("3 - Consultar astronauta por ID")
            print("4 - Atualizar astronauta")
            print("5 - Excluir astronauta")
            print("0 - Sair")

            opcao = input("Escolha uma opção: ")

            if opcao == "1":
                self.cadastrar_astronauta()

            elif opcao == "2":
                self.listar_astronautas()

            elif opcao == "3":
                self.consultar_astronauta()

            elif opcao == "4":
                self.atualizar_astronauta()

            elif opcao == "5":
                self.excluir_astronauta()

            elif opcao == "0":
                print("Encerrando o sistema...")
                break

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
            astronauta_id = create(
                nome,
                idade,
                emMissao,
                especialidade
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

    # UPDATE
    def atualizar_astronauta(self):

        print("\n===== ATUALIZAR ASTRONAUTA =====")

        try:
            astronauta_id = int(input("ID do astronauta: "))

            astronauta = read_by_id(astronauta_id)

            if astronauta is None:
                print("Astronauta não encontrado.")
                return

            print("Digite os novos dados:")

            nome = input("Novo nome: ")
            idade = input("Nova idade: ")
            emMissao = input("Está em missão? (s/n): ").lower()
            especialidade = input(
                "Nova especialidade (luas, planetas, cometas): "
            )

            update(
                astronauta_id,
                nome,
                idade,
                emMissao,
                especialidade
            )

            print("Astronauta atualizado com sucesso!")

        except ValueError as erro:
            print(f"Erro: {erro}")

    # DELETE
    def excluir_astronauta(self):

        print("\n===== EXCLUIR ASTRONAUTA =====")

        try:
            astronauta_id = int(input("ID do astronauta: "))

            astronauta = read_by_id(astronauta_id)

            if astronauta is None:
                print("Astronauta não encontrado.")
                return

            confirmar = input(
                f"Deseja excluir {astronauta.nome}? (s/n): "
            ).lower()

            if confirmar == "s":

                delete(astronauta_id)

                print("Astronauta excluído com sucesso!")

            else:
                print("Exclusão cancelada.")

        except ValueError as erro:
            print(f"Erro: {erro}")

