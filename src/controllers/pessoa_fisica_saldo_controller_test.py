from .pessoa_fisica_controller import PessoaFisicaController


class MockPersonRepository:
    def consultar_saldo(self, pessoa_fisica: str):
        return 250000


def test_saldo_pessoa_fisica():
    controller = PessoaFisicaController(MockPersonRepository())
    response = controller.consultar_saldo("nome teste")

    assert response == 250000
