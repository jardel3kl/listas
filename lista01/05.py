def qualidade(pesos, minimo, maximo):

    aprovadas = []
    descartadas = []

    for peso in pesos:

        if peso >= minimo and peso <= maximo:
            aprovadas.append(peso)

        else:
            descartadas.append(peso)

    if len(pesos) > 0:
        perda = (len(descartadas) / len(pesos)) * 100
    else:
        perda = 0.0

    return aprovadas, descartadas, perda


print(qualidade([100, 150, 180, 90, 200, 120], 120, 180))