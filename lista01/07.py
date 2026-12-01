def turbulencia(altitudes):

    houve_turbulencia = False
    maior_queda = 0

    for i in range(1, len(altitudes)):

        queda = altitudes[i - 1] - altitudes[i]

        if queda > maior_queda:
            maior_queda = queda

        if queda > 500:
            houve_turbulencia = True

    return houve_turbulencia, maior_queda


print(turbulencia([5000, 4800, 4200, 4300, 3500]))