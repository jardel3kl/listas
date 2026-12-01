
base = 2
expoente = 4


def potencia(base, expoente):

    if expoente == 0:
        return 1

    return base * potencia(base, expoente - 1)


resultado = potencia(base, expoente)

print(resultado)
