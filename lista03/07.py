matriz = [[1, 2], [3, 4], [5, 6]]

matriz[1][0] = 99

def transpor(matriz):
    matriz_nova = []

    for j in range(len(matriz[0])):
        linha = []

        for i in range(len(matriz)):
            linha.append(matriz[i][j])

        matriz_nova.append(linha)

    return matriz_nova


transposta = transpor(matriz)

print("Matriz original:", matriz)
print("Matriz transposta:", transposta)