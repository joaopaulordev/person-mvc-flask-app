from src.models.sqlite.entities.pessoa_fisica import PessoaFisica

class PessoaFisicaController:
    def __init__(self, pessoa_fisica_repository):
        self.pessoa_fisica_repository = pessoa_fisica_repository

    def criar_pessoa_fisica(self, pessoa: PessoaFisica):
        try:
            self.pessoa_fisica_repository.criar_pessoa_fisica(pessoa)
            return pessoa.to_dict()
        except Exception as exception:
            raise exception

    def listar_pessoas(self):
        try:
            lista_pessoas = self.pessoa_fisica_repository.listar_pessoas()
            if len(lista_pessoas) > 0:
                lista_pessoas_dict = [pessoa.to_dict() for pessoa in lista_pessoas]    
                return lista_pessoas_dict
            return []         
        except Exception as exception:
            raise exception

    def consultar_saldo(self, nome_pessoa_fisica):
        try:
            saldo = self.pessoa_fisica_repository.consultar_saldo(nome_pessoa_fisica)
            return saldo
        except Exception as exception:
            raise exception

    def sacar_dinheiro(self, quantia, nome_pessoa_fisica):
        try:
            mensagem = self.pessoa_fisica_repository.sacar_dinheiro(quantia, nome_pessoa_fisica)
            return mensagem
        except Exception as exception:
            raise exception

    def depositar_dinheiro(self, quantia, nome_pessoa_fisica):
        try:
            mensagem = self.pessoa_fisica_repository.depositar_dinheiro(quantia, nome_pessoa_fisica)            
            return mensagem
        except Exception as exception:
            raise exception

    def realizar_extrato(self, nome_pessoa_fisica):
        try:
            pessoa = self.pessoa_fisica_repository.realizar_extrato(nome_pessoa_fisica)
            return {
                "Nome": pessoa.nome_completo,
                "Saldo": pessoa.saldo,
                "categoria": pessoa.categoria
            }
        except Exception as exception:
            raise exception