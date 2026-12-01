
sensores = [
    (1, 32, 25),
    (2, 38, 30),
    (3, 28, 15),
    (4, 34, 40),
    (5, 40, 10)
]


def verificar_sensores(sensores):

    alertas = []
    temperaturas = []
    umidades = []

    for sensor in sensores:

        id_sensor = sensor[0]
        temperatura = sensor[1]
        umidade = sensor[2]

        if temperatura > 35 or umidade < 20:
            alertas.append(id_sensor)

        temperaturas.append(temperatura)
        umidades.append(umidade)

    maior_temperatura = temperaturas[0]
    menor_umidade = umidades[0]

    for temperatura in temperaturas:
        if temperatura > maior_temperatura:
            maior_temperatura = temperatura

    for umidade in umidades:
        if umidade < menor_umidade:
            menor_umidade = umidade

    return alertas, (maior_temperatura, menor_umidade)


alertas, picos = verificar_sensores(sensores)

print(alertas)
print(picos)
