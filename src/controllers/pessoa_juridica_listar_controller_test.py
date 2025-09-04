from src.models.sqlite.entities.pessoa_juridica import PessoaJuridica
from .pessoa_juridica_controller import PessoaJuridicaController

class MockPersonRepository:
    def listar_pessoas(self):
        return [
            PessoaJuridica(
                id=154, 
                faturamento=15000, 
                idade=10, 
                nome_fantasia="Empresa Teste",
                celular="44 48848488", 
                email_corporativo="empresateste@hotmail.com",
                categoria="Categoria A", 
                saldo=250999
            ),
            PessoaJuridica(
                id=34, 
                faturamento=125666, 
                idade=5, 
                nome_fantasia="Empresa Teste 2",
                celular="44 6766676", 
                email_corporativo="empresateste2@hotmail.com",
                categoria="Categoria B", 
                saldo=150023
            ),
        ]

def test_listar_pessoas_juridica():
    controller = PessoaJuridicaController(MockPersonRepository())
    response = controller.listar_pessoas()

    expected_response =  [
        {
            "id": 154,
            "faturamento": 15000,
            "idade": 10,
            "nome_fantasia": "Empresa Teste",
            "celular": "44 48848488",
            "email_corporativo": "empresateste@hotmail.com",
            "categoria": "Categoria A",
            "saldo": 250999
        },
        {
            "id": 34,
            "faturamento": 125666,
            "idade": 5,
            "nome_fantasia": "Empresa Teste 2",
            "celular": "44 6766676",
            "email_corporativo": "empresateste2@hotmail.com",
            "categoria": "Categoria B",
            "saldo": 150023
        }
    ]

    assert response == expected_response
