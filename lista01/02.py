# 2 - Deslocamento (Shift) à Direita: Crie uma função que receba uma lista e um inteiro n.
# A função deve retornar uma nova lista com os elementos deslocados n posições para a
# direita. Os elementos que "saírem" do final devem reaparecer no início.
    
def deslocar_direita(numeros, n):
    tamanho = len(numeros)

    n = n % tamanho

    deslocada = numeros[-n:] + numeros[:-n]

    return deslocada


numeros = [10, 20, 30, 40, 50]

print(deslocar_direita(numeros, 22))    