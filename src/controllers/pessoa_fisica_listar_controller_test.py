from src.models.sqlite.entities.pessoa_fisica import PessoaFisica
from .pessoa_fisica_controller import PessoaFisicaController

class MockPersonRepository:
    def listar_pessoas(self):
        return [
            PessoaFisica(
                id=100, renda_mensal=4500, idade=32, 
                nome_completo="Jose Aparecido",
                celular="4534353", email="email@hotmail.com",
                categoria="Categoria B", saldo=15200
            ),
            PessoaFisica(
                id=154, renda_mensal=3500, idade=36, 
                nome_completo="Pedro Martins",
                celular="454534776", email="pedro@hotmail.com",
                categoria="Categoria A", saldo=9650
            ),
        ]

def test_listar_pessoas_fisica():
    controller = PessoaFisicaController(MockPersonRepository())
    response = controller.listar_pessoas()

    expected_response =  [
        {
            "id": 100,
            "renda_mensal": 4500,
            "idade": 32,
            "nome_completo": "Jose Aparecido",
            "celular": "4534353",
            "email": "email@hotmail.com",
            "categoria": "Categoria B",
            "saldo": 15200
        },
        {
            "id": 154,
            "renda_mensal": 3500,
            "idade": 36,
            "nome_completo": "Pedro Martins",
            "celular": "454534776",
            "email": "pedro@hotmail.com",
            "categoria": "Categoria A",
            "saldo": 9650
        }
    ]

    assert response == expected_response
