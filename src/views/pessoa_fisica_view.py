from src.models.sqlite.entities.pessoa_fisica import PessoaFisica

class PessoaFisicaView:
    def __init__(self, pessoa_fisica_controller):
        self.pessoa_fisica_controller = pessoa_fisica_controller

    def cadastrar_pessoa_fisica(self, request):
        try:     
            pessoa = PessoaFisica(
                renda_mensal=request.get('renda_mensal'),
                idade=request.get('idade'),
                nome_completo=request.get('nome_completo'),
                celular = request.get('celular'),
                email=request.get('email'),
                categoria = request.get('categoria'),
                saldo=request.get('saldo')
            )

            response_person_dict = self.pessoa_fisica_controller.criar_pessoa_fisica(pessoa)

            return {
                "pessoa_fisica": response_person_dict,
                "msg": "Pessoa física cadastrada com sucesso."
            }
        except Exception as e:
            return str(e)


    def listar_pessoas(self):
        try:
            return self.pessoa_fisica_controller.listar_pessoas()
        except Exception as e:
            return str(e)


    def consultar_saldo(self, request):
        try:
            # Obter o nome da pessoa física do request
            nome_pessoa_fisica = request.get('nome_pessoa_fisica')

            # Chamar o método da controladora para consultar saldo
            saldo = self.pessoa_fisica_controller.consultar_saldo(nome_pessoa_fisica)

            # Retornar o saldo
            return f"Saldo da pessoa física {nome_pessoa_fisica}: {saldo}"

        except Exception as e:
            # Lidar com exceção
            return str(e)

    def sacar_dinheiro(self, request):
        try:
            # Obter os parâmetros do request
            quantia = request.get('quantia')
            nome_pessoa_fisica = request.get('nome_pessoa_fisica')

            # Chamar o método da controladora para sacar dinheiro
            mensagem = self.pessoa_fisica_controller.sacar_dinheiro(quantia, nome_pessoa_fisica)

            # Retornar a mensagem de saque
            return mensagem

        except Exception as e:
            # Lidar com exceção
            return str(e)


    def depositar_dinheiro(self, request):
        try:
            quantia = request.get('quantia')
            nome_pessoa_fisica = request.get('nome_pessoa_fisica')

            mensagem = self.pessoa_fisica_controller.depositar_dinheiro(quantia, nome_pessoa_fisica)
            return mensagem
        except Exception as e:            
            return str(e)


    def realizar_extrato(self, request):
        try:
            nome_pessoa_fisica = request.get('nome_pessoa_fisica')

            extrato = self.pessoa_fisica_controller.realizar_extrato(nome_pessoa_fisica)

            return extrato
        except Exception as e:            
            return str(e)