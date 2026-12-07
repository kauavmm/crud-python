from database.database import Database
from models.user_model import UserModel
from controllers.user_controller import UserController


def main() -> None:
    conexao = Database("database/users.db")
    conexao.criar_tabela()
    user_model = UserModel(conexao.db)
    user_controller = UserController(user_model)

    user_controller.criar_usuario('Kenize', '42', '456456456')

    usuarios = user_controller.listar_usuarios()
    for user in usuarios:
        print(f"Usuário N. {user["id"]}")
        print(f"Nome do Usuário: {user["nome"]}")
        print(f"Idade do Usuário: {user["idade"]}")
        print(f"Telemóvel do Usuário: {user["telemovel"]}")
        print(f"Criado em: {user["create_at"]}")
        print(f"Atualizado em: {user["update_at"]}\n")

    usuario = user_controller.buscar_usuario('2')
    if usuario is not None:
        print(f"O nome do usuário N. {usuario["id"]} é {usuario["nome"]}")

    usuario = user_controller.buscar_usuario('8')
    if usuario is None:
        print(f"Não tem usuário com esse ID.\n")

    if user_controller.atualizar_usuario('Kenize', '42', '111111111', 3):
        print(f"Usuário N. 3 atualizado com sucesso!\n")

    if user_controller.deletar_usuario(1):
        print(f"Usuário N. 1 deletado com sucesso!\n")
    else:
        print("Não existe usuário com ID=1.")

    conexao.desconectar()


if __name__ == "__main__":
    main()