from src.models.sqlite.entities.pessoa_fisica import PessoaFisica
from .pessoa_fisica_controller import PessoaFisicaController

class MockPersonRepository:
    def criar_pessoa_fisica(self, pessoa: PessoaFisica): pass


def test_criar_pessoas_fisica():
    pessoa = PessoaFisica(
        renda_mensal=2500,
        idade=43,
        nome_completo="Marcos Tadeu",
        celular = "44 4456565",
        email="emailteste@hotmail.com",
        categoria = "Categoria B",
        saldo=25520
    )

    controller = PessoaFisicaController(MockPersonRepository())
    response = controller.criar_pessoa_fisica(pessoa)
    
    assert response == pessoa.to_dict()