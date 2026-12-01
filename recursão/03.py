
numero = 5


def contagem(numero):

    if numero == 0:
        return

    print(numero)

    contagem(numero - 1)


contagem(numero)
