from database.database import Database
from models.user_model import UserModel


def main() -> None:
    conexao = Database("database/users.db")
    conexao.criar_tabela()
    user_model = UserModel(conexao.db)

    """ 
    nome = 'Kauã'
    idade = 22
    telemovel = '123123123'
    user_model.criar(nome, idade, telemovel) 
    """

    usuarios = user_model.listar()
    for user in usuarios:
        print(f"Usuário N. {user["id"]}")
        print(f"Nome do Usuário: {user["nome"]}")
        print(f"Idade do Usuário: {user["idade"]}")
        print(f"Telemóvel do Usuário: {user["telemovel"]}\n")

    usuario = user_model.buscar_por_id(1)
    if usuario is not None:
        print(f"O nome do usuário N. {usuario["id"]} é {usuario["nome"]}")

    usuario = user_model.buscar_por_id(4)
    if usuario is None:
        print(f"Não tem usuário com esse ID.\n")

    if user_model.atualizar('Vera', 50, '321321321', 2):
        print(f"Usuário N. 2 atualizado com sucesso!\n")

    if user_model.atualizar('Carlos', 55, '987654321', 4):
        print(f"Usuário N. 4 atualizado com sucesso!\n")
    else:
         print("Usuário não existe no banco de dados.\n")

    if user_model.deletar(3):
        print(f"Usuário N. 3 deletado com sucesso!\n")
    else:
        print("Não existe usuário com ID=3.")

    usuarios = user_model.listar()
    for user in usuarios:
        print(f"Usuário N. {user["id"]}")
        print(f"Nome do Usuário: {user["nome"]}")
        print(f"Idade do Usuário: {user["idade"]}")
        print(f"Telemóvel do Usuário: {user["telemovel"]}\n")

    conexao.desconectar()


if __name__ == "__main__":
    main()