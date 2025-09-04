from src.models.sqlite.entities.pessoa_juridica import PessoaJuridica
from .pessoa_juridica_controller import PessoaJuridicaController


class MockPersonRepository:
    def realizar_extrato(self, nome_pessoa_fisica):
        return PessoaJuridica(
            id=154, 
            faturamento=15000, 
            idade=5, 
            nome_fantasia="Empresa Teste",
            celular="44 48848488", 
            email_corporativo="empresateste@hotmail.com",
            categoria="Categoria A", 
            saldo=250999
        )

def test_extrato_pessoa_juridica():
    controller = PessoaJuridicaController(MockPersonRepository())
    response = controller.realizar_extrato("Empresa Teste")

    expected_response = {
        'Nome': 'Empresa Teste', 
        'Saldo': 250999, 
        'categoria': 'Categoria A'
    }

    assert response == expected_response