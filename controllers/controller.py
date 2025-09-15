from views.view import View
from models.model import Model

class Controller:
    def __init__(self, root):    
        print("  8-controller")
        self.view = View(root, self)
        self.model = Model(self)

    def acao_botao_1(self):  
        print("  9-controlller")    
        x = self.model.acessar_bd("Botão 1 acionado")
        self.view.caixa_texto.config(text=x)

        # Melhor substituir as linhas 12 e 13 pela linha 15:
        #self.view.caixa_texto.config(text=self.model.acessar_bd("Botão 1 acionado"))

    def acao_botao_2(self):   
        print("  10-controller")     
        self.view.caixa_texto.config(text=self.model.acessar_bd("Botão 2 acionado"))
