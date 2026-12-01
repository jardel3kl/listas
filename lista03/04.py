import numpy as np

numeros = np.arange(10, 51, 5)

quadrados = numeros ** 2

maiores_500 = quadrados[quadrados > 500]

print("Array original:", numeros)
print("Valores ao quadrado:", quadrados)
print("Valores maiores que 500:", maiores_500)