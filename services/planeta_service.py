
from entities.planeta import Planeta
from database.connection import get_connection


def create(nome, qtdLuas, tipo, habitavel):

    if not nome.strip():
        raise ValueError("Nome obrigatório.")

    try:
        qtdLuas = int(qtdLuas)
    except (ValueError, TypeError):
        raise ValueError("Quantidade de luas deve ser um número inteiro.")

    if qtdLuas < 0:
        raise ValueError("Quantidade de luas não pode ser negativa.")

    if not tipo.strip():
        raise ValueError("Tipo obrigatório.")

    if habitavel not in ("s", "n", True, False):
        raise ValueError("Habitável deve ser s ou n.")

    habitavel = habitavel == "s" if isinstance(habitavel, str) else habitavel

    planeta = Planeta(
        None,
        nome.strip(),
        qtdLuas,
        tipo.strip(),
        habitavel
    )

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO planetas
            (nome, qtdLuas, tipo, habitavel)
            VALUES (?, ?, ?, ?)
        """, (
            planeta.nome,
            planeta.qtdLuas,
            planeta.tipo,
            planeta.habitavel
        ))

        connection.commit()
        return cursor.lastrowid

    finally:
        connection.close()
