from database.database import Database


def main() -> None:
    conexao = Database("database/users.db")
    conexao.criar_tabela()


if __name__ == "main":
    main()