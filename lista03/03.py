vetor = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

indices_pares = vetor[::2]

numeros_impares = []

for numero in vetor:
    if numero % 2 != 0:
        numeros_impares.append(numero)

invertida = vetor[::-1]

print("Elementos dos indices pares:", indices_pares)
print("Numeros impares:", numeros_impares)
print("Lista invertida:", invertida)
