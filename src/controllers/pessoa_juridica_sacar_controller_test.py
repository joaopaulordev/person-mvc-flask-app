from .pessoa_juridica_controller import PessoaJuridicaController


class MockPersonRepository:
    def sacar_dinheiro(self, quantia: float, nome_pessoa_juridica: str) -> str:
        saldo = 18000
        return f"Saque de R${quantia} realizado com sucesso. Saldo restante: R${saldo-quantia}"


def test_sacar_pessoa_juridica():
    controller = PessoaJuridicaController(MockPersonRepository())
    response = controller.sacar_dinheiro(1000, "nome teste")

    assert response == "Saque de R$1000 realizado com sucesso. Saldo restante: R$17000"
