import sqlite3

class UserModel:
    def __init__(self, db: sqlite3.Connection) -> None:
        self.db = db


    def criar(self, nome: str, idade: int, telemovel: str) -> bool:
        cursor = self.db.cursor()
        cursor.execute(
            """
            INSERT INTO users (nome, idade, telemovel)
            VALUES (?, ?, ?)
            """, 
            (nome, idade, telemovel)
        )
        self.db.commit()
        cursor.close()
        return True


    def listar(self) -> list[sqlite3.Row]:
        cursor = self.db.cursor()
        cursor.execute(
            "SELECT * FROM users"
        )
        users = cursor.fetchall()
        cursor.close()
        return users


    def buscar_por_id(self, id: int) -> sqlite3.Row | None:
        cursor = self.db.cursor()
        cursor.execute(
            """
            SELECT * FROM users WHERE id = ?
            """, (id,)
        )
        user = cursor.fetchone()
        cursor.close()
        return user


    def atualizar(self, nome: str, idade: int, telemovel: str, id: int) -> bool:
        cursor = self.db.cursor()
        cursor.execute(
            """
            UPDATE users
            SET nome = ?, idade = ?, telemovel = ?, update_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """, (nome, idade, telemovel, id)
        )
        self.db.commit()
        atualizado = cursor.rowcount > 0
        cursor.close()
        return atualizado


    def deletar(self, id: int) -> bool:
        cursor = self.db.cursor()
        cursor.execute(
            """
            DELETE FROM users
            WHERE id = ?
            """, (id,)
        )
        self.db.commit()
        deletado = cursor.rowcount > 0
        cursor.close()
        return deletado