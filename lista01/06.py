def manutencao(trajetos, limite):

    total = 0
    dia = -1
    recolher = False

    for i in range(len(trajetos)):

        total += trajetos[i]

        if total > limite and dia == -1:
            dia = i
            recolher = True

    return total, dia, recolher


print(manutencao([100, 150, 200, 180, 120], 500))