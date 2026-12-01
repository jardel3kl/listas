
obstaculos = [
    (5, 5, 3),
    (8, 5, 2),
    (20, 20, 3),
    (30, 30, 4)
]

jogador = (6, 5, 2)


def colisao(obstaculos, jogador):

    qtde_colisoes = 0

    for obstaculo in obstaculos:

        distancia = abs(jogador[0] - obstaculo[0]) + abs(jogador[1] - obstaculo[1])

        soma_raios = jogador[2] + obstaculo[2]

        if distancia < soma_raios:
            qtde_colisoes += 1

    if qtde_colisoes > 0:
        resultado = True
    else:
        resultado = False

    return resultado, qtde_colisoes


resultado, quantidade = colisao(obstaculos, jogador)

print(resultado)
print(quantidade)
