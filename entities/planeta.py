class Planeta:
    def __init__(self, nome, qtdLuas, tipo, habitavel=True, id):
        self.nome = nome
        self.qtdLuas = qtdLuas
        self.tipo = tipo
        self.habitavel = habitavel
        self.id = id