from database.database import Database
from models.user_model import UserModel
from controllers.user_controller import UserController
from views.user_view import UserView


def main() -> None:
    conexao = Database("database/users.db")
    conexao.criar_tabela()
    
    user_model = UserModel(conexao.db)
    user_controller = UserController(user_model)
    user_view = UserView(user_controller)

    user_view.menu()

    conexao.desconectar()


if __name__ == "__main__":
    main()