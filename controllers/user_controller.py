import sqlite3
from models.user_model import UserModel

class UserController:
    def __init__(self, user_model: UserModel) -> None:
        self.user_model = user_model


    def criar_usuario(self, nome: str, idade: str, telemovel: str) -> bool | list[str]:
        dados = self._validar_dados(nome, idade, telemovel)
        if isinstance(dados, list):
            return dados
        
        nome_validado, idade_validada, telemovel_validado = dados
        return self.user_model.criar(nome_validado, idade_validada, telemovel_validado)


    def _validar_dados(self, nome: str, idade: str, telemovel: str) -> list[str] | tuple[str, int, str]:
        nome = nome.strip()
        telemovel = telemovel.strip()

        erros = []
        if not nome.replace(" ", "").isalpha():
            mensagem = "Digite um nome válido!"
            erros.append(mensagem)

        if not telemovel.isdigit():
            mensagem = "Digite um telemóvel válido!"
            erros.append(mensagem)
        elif len(telemovel) != 9:
            mensagem = "O telemóvel deve conter 9 dígitos!"
            erros.append(mensagem)

        try:
            idade_convertida = int(idade)
            if idade_convertida < 0 or idade_convertida > 120:
                mensagem = "Digite uma idade válida!"
                erros.append(mensagem)
        except ValueError:
            mensagem = "O campo idade recebe apenas números inteiros!"
            erros.append(mensagem)
        
        if erros:
            return erros

        return nome, idade_convertida, telemovel


    def listar_usuarios(self) -> list[sqlite3.Row]:
        usuarios = self.user_model.listar()
        return usuarios


    def buscar_usuario(self, id: str) -> str | sqlite3.Row | None:
        dados_id = self._validar_id(id)
        if isinstance(dados_id, str):
            return dados_id
        id_convertido = dados_id

        usuario = self.user_model.buscar_por_id(id_convertido)
        return usuario


    def _validar_id(self, id: str) -> str | int:
        try:
            id_convertido = int(id)
            if id_convertido <= 0:
                return "Digite um ID válido!"
        except ValueError:
            return "O campo ID recebe apenas números inteiros!"

        return id_convertido


    def atualizar_usuario(self, nome: str, idade: str, telemovel: str, id: str) -> str | list[str] | bool:
        dados = self._validar_dados(nome, idade, telemovel)
        if isinstance(dados, list):
            return dados

        nome, idade, telemovel = dados

        dados_id = self._validar_id(id)
        if isinstance(dados_id, str):
            return dados_id
        id_convertido = dados_id
        return self.user_model.atualizar(nome, idade, telemovel, id_convertido)


    def deletar_usuario(self, id: str) -> str | bool:
        dados_id = self._validar_id(id)
        if isinstance(dados_id, str):
            return dados_id
        id_convertido = dados_id

        return self.user_model.deletar(id_convertido)