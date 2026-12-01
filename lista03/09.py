produtos = []
quantidades = []

opcao = 0

while opcao != 5:

    print("MENU")
    print("1 - Cadastrar produto")
    print("2 - Listar estoque")
    print("3 - Atualizar quantidade")
    print("4 - Excluir produto")
    print("5 - Sair")

    opcao = int(input("Escolha uma opcao: "))

    if opcao == 1:
        nome = input("Nome do produto: ")
        quantidade = int(input("Quantidade: "))

        produtos.append(nome)
        quantidades.append(quantidade)

        print("Produto cadastrado.")

    elif opcao == 2:
        for i in range(len(produtos)):
            print(produtos[i], "-", quantidades[i])

    elif opcao == 3:
        nome = input("Qual produto deseja atualizar? ")

        if nome in produtos:
            posicao = produtos.index(nome)
            nova_quantidade = int(input("Nova quantidade: "))

            quantidades[posicao] = nova_quantidade

            print("Quantidade atualizada.")
        else:
            print("Produto nao encontrado.")

    elif opcao == 4:
        nome = input("Qual produto deseja excluir? ")

        if nome in produtos:
            posicao = produtos.index(nome)

            produtos.pop(posicao)
            quantidades.pop(posicao)

            print("Produto excluido.")
        else:
            print("Produto nao encontrado.")

    elif opcao == 5:
        print("Saindo do estoque...")

    else:
        print("Opcao invalida.")