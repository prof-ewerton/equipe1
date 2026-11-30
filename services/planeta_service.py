from entities.planeta import Planeta
from database.insatll import install

def create(self, nome, qtdLuas, tipo, habitavel ):
    if not nome.strip(): 
        raise ValueError("Nome obrigatório.")
    elif qtdLuas < 0:
        raise ValueError("Valor inexistente.")
    planeta = Planeta(None, nome.strip(), qtdLuas, tipo, habitavel=True)
    return self.install.create(planeta)