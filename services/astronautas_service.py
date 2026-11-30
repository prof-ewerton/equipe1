from entities.astronauta import Astronauta
from database.connection import get_connection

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

    emMissao = emMissao == "S"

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

#Listagem de astronautas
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
        
        cursor = connection.cursor()
        cursor.execute("""
            SELECT COUNT(*) FROM astronautas
        """)
        total = cursor.fetchall()

        for item in resultados:
            astronauta = Astronauta(
                item[0],
                item[1],
                item[2],
                bool(item[3]),
                item[4]
            )

            astronautas.append(astronauta)

        return (astronautas, total)

    finally:
        connection.close()
        
#Listagem por ID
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

