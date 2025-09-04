from .pessoa_juridica_controller import PessoaJuridicaController


class MockPersonRepository:
    def consultar_saldo(self, pessoa_juridica: str):
        return 515888


def test_saldo_pessoa_juridica():
    controller = PessoaJuridicaController(MockPersonRepository())
    response = controller.consultar_saldo("empresa teste")

    assert response == 515888
