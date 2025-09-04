from .pessoa_fisica_controller import PessoaFisicaController


class MockPersonRepository:
    def sacar_dinheiro(self, quantia: float, nome_pessoa_fisica: str) -> str:
        saldo = 2500
        return f"Saque de R${quantia} realizado com sucesso. Saldo restante: R${saldo-quantia}"


def test_sacar_pessoa_fisica():
    controller = PessoaFisicaController(MockPersonRepository())
    response = controller.sacar_dinheiro(1000, "nome teste")

    assert response == "Saque de R$1000 realizado com sucesso. Saldo restante: R$1500"
