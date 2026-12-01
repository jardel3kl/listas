numeros = []

n = int(input("Quantos numeros deseja cadastrar? "))

for i in range(n):
    numero = int(input("Digite um numero: "))
    numeros.append(numero)

maior = numeros[0]
menor = numeros[0]
soma = 0
qtde_pares = 0

for numero in numeros:
    soma += numero

    if numero > maior:
        maior = numero

    if numero < menor:
        menor = numero

    if numero % 2 == 0:
        qtde_pares += 1

media = soma / len(numeros)

print("Maior:", maior)
print("Menor:", menor)
print("Media:", media)
print("Quantidade de pares:", qtde_pares)
