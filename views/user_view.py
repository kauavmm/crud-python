from controllers.user_controller import UserController

class UserView:
    def __init__(self, user_controller: UserController) -> None:
        self.user_controller = user_controller


    def menu(self) -> None:
        opcoes = {
            1: 'Cadastrar usuário',
            2: 'Listar usuários',
            3: 'Buscar usuário',
            4: 'Atualizar usuário',
            5: 'Deletar usuário',
            6: 'Sair'
        }

        while True:
            print("\n==== Gestão de Usuários ====")
            for chave, valor in opcoes.items():
                print(f"{chave} - {valor}")
            try:
                opcao = int(input("Escolha uma opção: "))
            except ValueError:
                print(f"Digite um número entre {min(opcoes)} e {max(opcoes)}!")
                self.pausar()
                continue

            match opcao:
                case 1:
                    print("\n==== Cadastrar Usuário ====")
                    nome = input("Digite o nome: ")
                    idade = input("Digite a idade: ")
                    telemovel = input("Digite o telemovel: ")

                    dados = self.user_controller.criar_usuario(nome, idade, telemovel)
                    if isinstance(dados, list):
                        print("\nErro:")
                        for erro in dados:
                            print(erro)
                        self.pausar()
                    elif dados:
                        print("Usuário cadastrado com sucesso!")
                        self.pausar()
                    else:
                        print("Falha ao cadastrar usuário.")
                        self.pausar()
                        
                case 2:
                    usuarios = self.user_controller.listar_usuarios()
                    if usuarios == []:
                        print("Nenhum usuário cadastrado.")
                        self.pausar()
                        continue
                    else:
                        print("\n==== Usuários ====")
                        for usuario in usuarios:
                            print(f"Usuário N° {usuario["id"]}:")
                            print(f"Nome: {usuario["nome"]}")
                            print(f"Idade: {usuario["idade"]}")
                            print(f"Telemóvel: {usuario["telemovel"]}")
                            print(f"Criado em: {usuario["create_at"]}")
                            print(f"Atualizado em: {usuario["update_at"]}\n")
                        self.pausar()

                case 3:
                    print("\n==== Buscar Usuário ====")
                    id = input("Digite o ID: ")
                    usuario = self.user_controller.buscar_usuario(id)
                    if isinstance(usuario, str):
                        print(usuario)
                        self.pausar()
                    elif usuario is None:
                        print("Não existe um usuário com esse ID.")
                        self.pausar()
                    else:
                        print(f"Usuário N° {usuario["id"]}:")
                        print(f"Nome: {usuario["nome"]}")
                        print(f"Idade: {usuario["idade"]}")
                        print(f"Telemóvel: {usuario["telemovel"]}")
                        print(f"Criado em: {usuario["create_at"]}")
                        print(f"Atualizado em: {usuario["update_at"]}\n")
                        self.pausar()

                case 4:
                    usuarios = self.user_controller.listar_usuarios()
                    if usuarios == []:
                        print("Nenhum usuário cadastrado.")
                        self.pausar()
                        continue
                    else:
                        print("\n==== Usuários ====")
                        for usuario in usuarios:
                            print(f"Usuário N° {usuario["id"]}:")
                            print(f"Nome: {usuario["nome"]}")
                            print(f"Idade: {usuario["idade"]}")
                            print(f"Telemóvel: {usuario["telemovel"]}\n")
                        id_usuario = input("Digite o ID do usuário: ")

                        usuario = self.user_controller.buscar_usuario(id_usuario)
                        if isinstance(usuario, str):
                            print(usuario)
                            self.pausar()
                            continue
                        elif usuario is None:
                            print("Não existe um usuário com esse ID.")
                            self.pausar()
                            continue
                        else:
                            print(f"\n==== Usuário N° {usuario["id"]} ====")
                            print(f"Nome: {usuario["nome"]}")
                            print(f"Idade: {usuario["idade"]}")
                            print(f"Telemóvel: {usuario["telemovel"]}")
                            print(f"Criado em: {usuario["create_at"]}")
                            print(f"Atualizado em: {usuario["update_at"]}\n")

                        print(f"\n==== Atualizar Usuário N° {usuario["id"]} ====")
                        nome = input("Digite o nome: ")
                        idade = input("Digite a idade: ")
                        telemovel = input("Digite o telemovel: ")
                        dados = self.user_controller.atualizar_usuario(nome, idade, telemovel, id_usuario)
                        if isinstance(dados, list):
                            print("\nErro:")
                            for erro in dados:
                                print(erro)
                            self.pausar()
                        elif isinstance(dados, str):
                            print(dados)
                            self.pausar()
                        elif dados:
                            print("Usuário atualizado com sucesso!")
                            self.pausar()
                        else:
                            print("Falha ao atualizar usuário.")
                            self.pausar()

                case 5:
                    usuarios = self.user_controller.listar_usuarios()
                    if usuarios == []:
                        print("Nenhum usuário cadastrado.")
                        self.pausar()
                        continue
                    else:
                        print("\n==== Usuários ====")
                        for usuario in usuarios:
                            print(f"Usuário N° {usuario["id"]}:")
                            print(f"Nome: {usuario["nome"]}")
                            print(f"Idade: {usuario["idade"]}")
                            print(f"Telemóvel: {usuario["telemovel"]}\n")
                        id_usuario = input("Digite o ID do usuário: ")

                        dados = self.user_controller.deletar_usuario(id_usuario)
                        if isinstance(dados, str):
                            print(dados)
                            self.pausar()
                        elif dados:
                            print("Usuário deletado com sucesso!")
                            self.pausar()
                        else:
                            print("Usuário não existe.")
                            self.pausar()

                case 6:
                    break

                case _:
                    print("Digite uma opção válida!")
                    self.pausar()
                

    def pausar(self) -> None:
        input("Aperte ENTER...")