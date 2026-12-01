
carrinho = [
    (101, 2, 15.50),
    (102, 3, 20.00),
    (103, 1, 50.00),
    (104, 4, 10.00)
]


def calcular(carrinho):

    valores = []
    codigos = []
    total = 0

    for produto in carrinho:
        codigo = produto[0]
        quantidade = produto[1]
        preco = produto[2]

        valor_item = quantidade * preco

        valores.append(valor_item)
        codigos.append(codigo)

        total += valor_item

    maior = max(valores)
    posicao = valores.index(maior)

    produto_caro = (codigos[posicao], maior)

    return total, produto_caro


total, produto_caro = calcular(carrinho)

print(total)
print(produto_caro)
