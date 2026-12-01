import numpy as np

matriz = np.random.randint(10, 100, (4, 4))

soma_linhas = np.sum(matriz, axis=1)
media_colunas = np.mean(matriz, axis=0)

matriz_nova = matriz.reshape(2, 8)

print("Matriz original:")
print(matriz)

print("Soma de cada linha:", soma_linhas)
print("Media de cada coluna:", media_colunas)

print("Matriz 2x8:")
print(matriz_nova)

