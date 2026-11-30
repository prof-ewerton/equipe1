from entities.galaxia import Galaxia
from database.connection import get_connection

def create(self, nome, qtdEstrela, tipo, habitavel):
    
    if not nome.strip():
        raise ValueError("Nome obrigatório.")
    
    try:
        qtdEstrela = int(qtdEstrela)
    except (ValueError, TypeError):
        raise ValueError("Quantidade de estrelas deve ser um número inteiro.")
    
    if qtdEstela < 0:
        raise ValueError("Quantidade de estrelas não pode ser negativa.")
        
    if habitavel not in ("s", "n"):
        raise ValueError("Habitável deve ser s ou n.")
    
    habitavel = habitavel == "s"
    
    tipos = ["gasosa", "luminosa", "terrosa"]
    
    if tipo not in tipos:
        raise ValueError("Tipo inválido. Use: gasosa, luminosa ou terrosa.")
        
    galaxia = Galaxia(
        None,
        nome.strip(),
        qtdEstrela,
        tipo,
        habitavel
    )
    
    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO galaxias
            (nome, qtdEstrela, tipo, habitavel)
            VALUES (?, ?, ?, ?)
        """, (
            galaxia.nome,
            galaxia.qtdEstrela,
            galaxia.tipo,
            galaxia.habitavel
        ))

        connection.commit()

        return cursor.lastrowid

    finally:
        connection.close()


 def delete_id_galaxia(galaxia_id):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM galaxias WHERE id = ?", (galaxia_id,))
        connection.commit()
        return cursor.rowcount > 0
    finally:
        connection.close()
        
        