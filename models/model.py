class Model:
    def __init__(self, controller):
        self.controller = controller
        print("  6-model")
        self.db_connection = None  # Conexão com banco de dados

    def acessar_bd(self, acao: str):
        print("  7-model")
        return "Consultei o BD! vindo de '"+acao+"'"

