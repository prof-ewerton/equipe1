
from database.connection import get_connection


def install():

    connection = get_connection()

    try:
        cursor = connection.cursor()
        
        cursor.execute("DROP TABLE IF EXISTS astronautas")
        
        # Tabela astronautas
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS astronautas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                idade INTEGER NOT NULL,
                emMissao BOOLEAN NOT NULL,
                especialidade TEXT NOT NULL
            )
        """)

        # Tabela galaxias
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS galaxias (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                qtdEstrela INTEGER,
                tipo TEXT,
                habitavel BOOLEAN NOT NULL DEFAULT TRUE
            )
        """)

        # Tabela planetas
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS planetas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                qtdLuas INTEGER,
                tipo TEXT,
                habitavel BOOLEAN NOT NULL DEFAULT TRUE
            )
        """)

        # Cinco astronautas iniciais
        cursor.execute("SELECT COUNT(*) FROM astronautas")

        if cursor.fetchone()[0] == 0:

            astronautas_iniciais = [
                ("Natalia", 19, True, "luas"),
                ("Ediene", 22, False, "planetas"),
                ("Jamili", 21, True, "cometas"),
                ("Lucas", 20, False, "luas"),
                ("Felipe", 21, True, "planetas")
            ]

            cursor.executemany("""
                INSERT INTO astronautas
                (nome, idade, emMissao, especialidade)
                VALUES (?, ?, ?, ?)
            """, astronautas_iniciais)

        connection.commit()

        print("Banco instalado com sucesso!")
        print("Tabelas astronautas, galaxias e planetas verificadas.")

    except Exception as erro:
        connection.rollback()
        print(f"Erro ao instalar banco: {erro}")

    finally:
        connection.close()


if __name__ == "__main__":
    install()
