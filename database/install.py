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
        
        #Apaga a tabela caso exista
        cursor.execute("DROP TABLE IF EXISTS galaxias")
         #Tabela galaxias 
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS galaxias(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                qtdEstrela INTEGER,
                habitavel BOOL NOT NULL DEFAULT TRUE,
                tipo TEXT
             )
        """)
            
        if cursor.fetchone()[0] == 0:
            #Galaxias iniciais
            galaxias_iniciais = [
                ("Via lactea", 12, True, "gasosa"),
                ("Andromeda", 7, False, "luminosa"),
                ("Cinturião", 20, True, "terrosa"),
                ("Terraformar", 5, False, "gasosa"),
                ("Escaldante", 15, True, "luminosa")]
            
            #Insere registros na tabelas
            cursor.executemany(""" INSERT INTO galaxias
                (nome, qtdEstrela, habitavel, tipo)
                VALUES (?, ?, ?, ?)
            """, galaxias_iniciais)
            
 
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
        print("Banco instalado com sucesso!")
        print("5 astronautas cadastrados.")

    except Exception as erro:
        connection.rollback()
        print(f"Erro ao instalar banco: {erro}")

    finally:
        connection.close()


if __name__ == "__main__":
    install()
    

       
