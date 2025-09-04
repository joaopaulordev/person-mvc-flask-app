from src.models.sqlite.entities.pessoa_juridica import PessoaJuridica
from .pessoa_juridica_controller import PessoaJuridicaController

class MockPersonRepository:
    def criar_pessoa_juridica(self, pessoa: PessoaJuridica): pass


def test_criar_pessoas_juridica():
    pessoa = PessoaJuridica(
        faturamento=12500,
        idade=8,
        nome_fantasia="Empresa Teste",
        celular="44 432422343",
        email_corporativo="empresateste@hotmail.com",
        categoria = "Categoria A",
        saldo=250999
    )

    controller = PessoaJuridicaController(MockPersonRepository())
    response = controller.criar_pessoa_juridica(pessoa)
    
    assert response == pessoa.to_dict()