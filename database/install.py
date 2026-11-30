from database.connection import get_connection

def install():
    connection = get_connection()
    try:
        cursor = connection.cursor()

        # Tabela astronautas
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS astronautas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                idade INTEGER,
                emMissao BOOLEAN NOT NULL DEFAULT TRUE,
                especialidade TEXT NOT NULL
            )
        """)

        # Tabela galaxias 
        cursor.execute("DROP TABLE IF EXISTS galaxias")
        cursor.execute("""
            CREATE TABLE galaxias (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                qtdEstrela INTEGER,
                habitavel BOOLEAN NOT NULL DEFAULT TRUE,
                tipo TEXT
            )
        """)

        cursor.execute("SELECT COUNT(*) FROM astronautas")
        if cursor.fetchone()[0] == 0:
            astronautas_iniciais = [
                ("Natalia", 19, True, "luas"),
                ("Ediene", 22, False, "planetas"),
                ("Jamili", 21, True, "cometas"),
                ("Lucas", 20, False, "buracos negros"),
                ("Felipe", 21, True, "estrelas")
            ]
            cursor.executemany(
                "INSERT INTO astronautas (nome, idade, emMissao, especialidade) VALUES (?, ?, ?, ?)",
                astronautas_iniciais
            )

        galaxias_iniciais = [
            ("Via lactea", 12, True, "gasosa"),
            ("Andromeda", 7, False, "luminosa"),
            ("Cinturao", 20, True, "terrosa"),
            ("Nebulosa", 5, False, "gasosa"),
            ("Orion", 15, True, "luminosa")
        ]
        cursor.executemany(
            "INSERT INTO galaxias (nome, qtdEstrela, habitavel, tipo) VALUES (?, ?, ?, ?)",
            galaxias_iniciais
        )

        connection.commit()
    finally:
        connection.close()

if __name__ == "__main__":
    install()
