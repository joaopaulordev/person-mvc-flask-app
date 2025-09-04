from src.models.sqlite.entities.pessoa_juridica import PessoaJuridica

class PessoaJuridicaController:
    def __init__(self, pessoa_juridica_repository):
        self.pessoa_juridica_repository = pessoa_juridica_repository

    def criar_pessoa_juridica(self, pessoa: PessoaJuridica):
        try:
            self.pessoa_juridica_repository.criar_pessoa_juridica(pessoa)
            return pessoa.to_dict()
        except Exception as exception:
            raise exception
        
    def listar_pessoas(self):
        try:
            lista_pessoas = self.pessoa_juridica_repository.listar_pessoas()
            if len(lista_pessoas) > 0:
                lista_pessoas_dict = [pessoa.to_dict() for pessoa in lista_pessoas]    
                return lista_pessoas_dict
            return []         
        except Exception as exception:
            raise exception

    def consultar_saldo(self, nome_pessoa_juridica):
        try:
            saldo = self.pessoa_juridica_repository.consultar_saldo(nome_pessoa_juridica)
            return saldo
        except Exception as exception:
            raise exception

    def sacar_dinheiro(self, quantia, nome_pessoa_juridica):
        try:
            mensagem = self.pessoa_juridica_repository.sacar_dinheiro(quantia, nome_pessoa_juridica)
            return mensagem
        except Exception as exception:
            raise exception
        
    def depositar_dinheiro(self, quantia, nome_pessoa_juridica):
        try:
            mensagem = self.pessoa_juridica_repository.depositar_dinheiro(quantia, nome_pessoa_juridica)            
            return mensagem
        except Exception as exception:
            raise exception

    def realizar_extrato(self, nome_pessoa_juridica):
        try:
            pessoa = self.pessoa_juridica_repository.realizar_extrato(nome_pessoa_juridica)
            return {
                    "Nome": pessoa.nome_fantasia,
                    "Saldo": pessoa.saldo,
                    "categoria": pessoa.categoria,
                }
        except Exception as exception:
            raise exception