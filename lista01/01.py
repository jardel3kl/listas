# 1 - Média Móvel: Escreva uma função que receba uma lista de números e um número
# inteiro k (tamanho da janela). A função deve retornar uma lista com as médias de cada
# sublista contígua de tamanho k.



numeros = [1,2,3,5,6]
k = int(input("Escreva o valor de K: "))
contigua = []


def media(numeros,k):
    
    for i in range(len(numeros) - k + 1):
        janela = numeros[i:i + k]
        media = sum(janela) / k
        contigua.append(media)

    print(contigua)

media(numeros,k)