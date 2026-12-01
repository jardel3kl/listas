# 3 - Concatenação Alternada: Desenvolva uma função que receba duas listas (de
# tamanhos possivelmente diferentes) e retorne uma única lista intercalando os elementos
# de ambas até o fim da menor, adicionando o restante da maior ao final.



lista1 = [1,2,3]
lista2 = [1,2,3,4,5]


def concatenar(lista1,lista2):
    concatenada = []

    if len(lista1) > len(lista2):

        
        lista1,lista2=[lista2,lista1]


    for i in range(len(lista1)):
        
        concatenada.append(lista1[i])
        concatenada.append(lista2[i])
    for i in range(len(lista1),len(lista2)):
        concatenada.append(lista2[i])
    return concatenada
    
       


print(concatenar(lista1,lista2))
