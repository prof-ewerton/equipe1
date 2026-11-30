from entities.planeta import Planeta
from database.install import install

def create(nome, qtdLuas, tipo, habitavel):
    if not nome.strip():
        raise ValueError("Nome obrigatório.")

    elif int(qtdLuas) < 0:
        raise ValueError("Quantidade de luas inválida.")

    planeta = Planeta(
        nome.strip(),
        int(qtdLuas),
        tipo,
        habitavel,
        None
    )

    return install.create(planeta)