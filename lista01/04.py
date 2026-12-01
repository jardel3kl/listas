# 4 - Merge de Listas Ordenadas: Desenvolva uma função que receba duas listas que já
# estão ordenadas de forma crescente. A função deve retornar uma única lista contendo
# todos os elementos de ambas, também ordenada. Não é permitido concatenar e aplicar
# algoritmo de ordenação depois.

# Utilizar um indice para cada lista i e j iniciando no 0
#enquanto o indice i  e o j 

def juntar_ordenadas(lista1, lista2):

    resultado = []

    i = 0
    j = 0

    while i < len(lista1) and j < len(lista2):

        if lista1[i] < lista2[j]:
            resultado.append(lista1[i])
            i += 1

        else:
            resultado.append(lista2[j])
            j += 1

    while i < len(lista1):
        resultado.append(lista1[i])
        i += 1

    while j < len(lista2):
        resultado.append(lista2[j])
        j += 1

    return resultado


print(juntar_ordenadas([1, 5, 8, 12], [2, 4, 9, 15]))