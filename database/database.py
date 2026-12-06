import sqlite3

class Database:
    def __init__(self, caminho: str) -> None:
        self.caminho = caminho
        self.db = self.conectar()


    def conectar(self) -> sqlite3.Connection:
        conexao = sqlite3.connect(self.caminho)
        conexao.row_factory = sqlite3.Row
        return conexao


    def desconectar(self) -> None:
        self.db.close()


    def criar_tabela(self) -> None:
        cursor = self.db.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                nome TEXT NOT NULL,
                idade INTEGER NOT NULL,
                telemovel TEXT NOT NULL,
                create_at TEXT DEFAULT CURRENT_TIMESTAMP,
                update_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        self.db.commit()