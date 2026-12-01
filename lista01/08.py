def apuracao(votos):

    resultado = []

    for voto in votos:

        encontrado = False

        for candidato in resultado:

            if candidato[0] == voto:
                candidato[1] += 1
                encontrado = True

        if encontrado == False:
            resultado.append([voto, 1])

    vencedor = None
    maior_voto = 0
    brancos = 0

    for candidato in resultado:

        if candidato[0] == 0:
            brancos = candidato[1]

        elif candidato[1] > maior_voto:
            maior_voto = candidato[1]
            vencedor = candidato[0]

    if len(votos) > 0:
        porcentagem = (brancos / len(votos)) * 100
    else:
        porcentagem = 0.0

    return resultado, vencedor, porcentagem


print(apuracao([1, 2, 1, 0, 3, 2, 1, 0, 3, 1]))