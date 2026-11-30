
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
            #Ate aqui ok
 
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
        # Insere os registros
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
