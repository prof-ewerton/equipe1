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
        
         #Tabela galaxias 
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS galaxias(
                id INTEGER PRIMARY KEY,
                nome TEXT NOT NULL,
                qtdEstrela INTEGER,
                tipo TEXT,
                habitavel BOOL NOT NULL DEFAULT TRUE
             )
        """)
            
        def create(self, galaxia):
            cursor.execute("""
                INSERT INTO VALUES itens (
                "Via lactea", 12, "gasosa", True,
                "Andromeda", 7, "luminosa", False,
                "Cinturião", 20, "terrosa", True,
                "Terraformar", 3, "venenosa", False,
                "Escaldante", 30, "flamejante", False
                 )
             """, (galaxia.nome, galaxia.qtdEstrela, galaxia.tipo, galaxia.habitavel))
 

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
    

       
