from src.models.sqlite.entities.pessoa_juridica import PessoaJuridica
from src.models.sqlite.interfaces.cliente_repository import Cliente


class PessoaJuridicaRepository(Cliente):
    def __init__(self, db_connection) -> None:
        self.__db_connection = db_connection

    def criar_pessoa_juridica(self, pessoa: PessoaJuridica) -> None:
        with self.__db_connection as database:
            try:
                database.session.add(pessoa)
                database.session.commit()
            except Exception as exception:
                database.session.rollback()
                raise exception
            

    def listar_pessoas(self):
        with self.__db_connection as database:
            try:
                lista_pessoas = database.session.query(PessoaJuridica).all()
                return lista_pessoas
            except Exception as exception:
                database.session.rollback()
                raise exception
            

    def consultar_saldo(self, pessoa_juridica):
        with self.__db_connection as database:
            try:
                consulta = database.session.query(PessoaJuridica).filter_by(nome_fantasia=pessoa_juridica).first()
                return consulta.saldo
            except Exception as exception:
                database.session.rollback()
                raise exception

    def __atualizar_saldo(self, saldo, pessoa_juridica):
         with self.__db_connection as database:
            try:                
                person_to_updade = database.session.query(PessoaJuridica).filter_by(nome_fantasia=pessoa_juridica).first()
                if person_to_updade:
                     person_to_updade.saldo = saldo
                     database.session.commit()                
            except Exception as exception:
                database.session.rollback()
                raise exception

    def sacar_dinheiro(self, quantia, pessoa_juridica):
        limite_saque = 10000
        saldo = self.consultar_saldo(pessoa_juridica)

        if quantia <= limite_saque and quantia <= saldo:
            saldo -= quantia
            self.__atualizar_saldo(saldo, pessoa_juridica)
            return f"Saque de R${quantia} realizado com sucesso. Saldo restante: R${saldo}"
        else:
            return "Erro: Quantia de saque excede o limite ou saldo insuficiente."

    def depositar_dinheiro(self, quantia, pessoa_juridica):
        try:            
            saldo = self.consultar_saldo(pessoa_juridica)
            saldo += quantia
            self.__atualizar_saldo(saldo, pessoa_juridica)
            return f"Depósito de R${quantia} realizado com sucesso. Saldo atual: R${saldo}"
        except Exception as exception:
            raise exception


    def realizar_extrato(self, pessoa_juridica):
        with self.__db_connection as database:
            try:
                pessoa = database.session.query(PessoaJuridica).filter_by(nome_fantasia=pessoa_juridica).first()
                return pessoa
            except Exception as exception:
                raise exception