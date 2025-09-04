from src.models.sqlite.entities.pessoa_fisica import PessoaFisica
from .pessoa_fisica_controller import PessoaFisicaController


class MockPersonRepository:
    def realizar_extrato(self, nome_pessoa_fisica):
        return PessoaFisica(
            id=154, renda_mensal=3500, idade=36, 
            nome_completo="Pedro Martins",
            celular="454534776", email="pedro@hotmail.com",
            categoria="Categoria A", saldo=9650
        )

def test_extrato_pessoa_fisica():
    controller = PessoaFisicaController(MockPersonRepository())
    response = controller.realizar_extrato("Pedro Martins")

    expected_response = {
        'Nome': 'Pedro Martins', 
        'Saldo': 9650, 
        'categoria': 
        'Categoria A'
    }

    assert response == expected_response