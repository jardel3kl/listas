matriz = []

for i in range(3):
    linha = []

    for j in range(3):
        numero = int(input("Digite um numero: "))
        linha.append(numero)

    matriz.append(linha)

print("Matriz:")

for i in range(3):
    for j in range(3):
        print(matriz[i][j], end=" ")
    print()

diagonal_principal = []
diagonal_secundaria = []

for i in range(3):
    for j in range(3):
        if i == j:
            diagonal_principal.append(matriz[i][j])

        if i + j == 2:
            diagonal_secundaria.append(matriz[i][j])

print("Diagonal principal:", diagonal_principal)
print("Diagonal secundaria:", diagonal_secundaria)