opcao = 0

while opcao != 6:
    print("1 - Criar arquivo")
    print("2 - Incluir produto")
    print("3 - Procurar produto")
    print("4 - Atualizar produto")
    print("5 - Remover produto")
    print("6 - Sair")

    opcao = int(input("Digite a opcao: "))

    if opcao == 1:
        arquivo = open("produtos.csv", "w")
        arquivo.write("codigo;descricao;preco\n")
        arquivo.close()

        print("Arquivo criado!")

    elif opcao == 2:
        codigo = input("Codigo: ")

        arquivo = open("produtos.csv", "r")
        produtos = arquivo.readlines()
        arquivo.close()

        encontrou = False

        for linha in produtos[1:]:
            dados = linha.strip().split(";")

            if dados[0] == codigo:
                encontrou = True

        if encontrou == False:
            descricao = input("Descricao: ")
            preco = input("Preco: ")

            arquivo = open("produtos.csv", "a")
            arquivo.write(codigo + ";" + descricao + ";" + preco + "\n")
            arquivo.close()

            print("Produto incluido")
        else:
            print("Codigo ja cadastrado")

    elif opcao == 3:
        codigo = input("Codigo do produto: ")

        arquivo = open("produtos.csv", "r")
        produtos = arquivo.readlines()
        arquivo.close()

        encontrou = False

        for linha in produtos[1:]:
            dados = linha.strip().split(";")

            if dados[0] == codigo:
                encontrou = True
                print("Codigo:", dados[0])
                print("Descricao:", dados[1])
                print("Preco:", dados[2])

        if encontrou == False:
            print("Produto nao encontrado")

    elif opcao == 4:
        codigo = input("Codigo do produto que deseja alterar: ")

        arquivo = open("produtos.csv", "r")
        produtos = arquivo.readlines()
        arquivo.close()

        novos_produtos = [produtos[0]]
        encontrou = False

        for linha in produtos[1:]:
            dados = linha.strip().split(";")

            if dados[0] == codigo:
                encontrou = True
                descricao = input("Nova descricao: ")
                preco = input("Novo preco: ")

                nova_linha = codigo + ";" + descricao + ";" + preco + "\n"
                novos_produtos.append(nova_linha)
            else:
                novos_produtos.append(linha)

        arquivo = open("produtos.csv", "w")
        for linha in novos_produtos:
            arquivo.write(linha)
        arquivo.close()

        if encontrou == True:
            print("Produto atualizado")
        else:
            print("Produto nao encontrado")

    elif opcao == 5:
        codigo = input("Codigo do produto que deseja remover: ")

        arquivo = open("produtos.csv", "r")
        produtos = arquivo.readlines()
        arquivo.close()

        novos_produtos = [produtos[0]]
        encontrou = False

        for linha in produtos[1:]:
            dados = linha.strip().split(";")

            if dados[0] == codigo:
                encontrou = True
            else:
                novos_produtos.append(linha)

        arquivo = open("produtos.csv", "w")
        for linha in novos_produtos:
            arquivo.write(linha)
        arquivo.close()

        if encontrou == True:
            print("Produto removido")
        else:
            print("Produto nao encontrado")

    elif opcao == 6:
        print("Programa encerrado")

    else:
        print("Opcao invalida")

