
numeros = [10, 20, 30, 40, 50]


def somar(numeros):

    if len(numeros) == 0:
        return 0

    return numeros[0] + somar(numeros[1:])


resultado = somar(numeros)

print(resultado)
