opcao = 0

while opcao != 3:
    print("1 - Criar")
    print("2 - Incluir")
    print("3 - Sair")

    opcao = int(input("Digite a opcao desejada: "))

    if opcao == 1:
        arquivo = open("notas.txt", "w")
        arquivo.write("numero;nome;nota1;nota2\n")
        arquivo.close()

        print("Arquivo criado!")

    elif opcao == 2:
        while True:
            numero = input("Numero (ENTER para terminar): ")

            if numero == "":
                break

            nome = input("Nome: ")
            nota1 = input("Nota 1: ")
            nota2 = input("Nota 2: ")

            arquivo = open("notas.txt", "a")
            arquivo.write(numero + ";" + nome + ";" + nota1 + ";" + nota2 + "\n")
            arquivo.close()

        arquivo = open("notas.txt", "r")
        registros = arquivo.readlines()
        arquivo.close()

        for linha in registros[1:]:
            dados = linha.strip().split(";")

            media = (float(dados[2]) + float(dados[3])) / 2

            print("Numero:", dados[0])
            print("Nome:", dados[1])
            print("Nota 1:", dados[2])
            print("Nota 2:", dados[3])
            print("Media:", media)

    elif opcao == 3:
        print("Programa encerrado!")

    else:
        print("Opcao invalida!")
