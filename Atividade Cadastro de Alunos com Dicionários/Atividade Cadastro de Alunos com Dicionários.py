
alunos = {}

opcao = 0

while opcao != 6:

    print("CADASTRO DE ALUNOS")
    print("1 - Adicionar aluno")
    print("2 - Remover aluno")
    print("3 - Calcular media de todos")
    print("4 - Aluno com maior media")
    print("5 - Exibir todos os alunos")
    print("6 - Sair")

    opcao = int(input("Escolha uma opcao: "))


    if opcao == 1:

        nome = input("Digite o nome do aluno: ")

        if nome not in alunos:

            notas = []

            for i in range(4):
                nota = float(input("Digite a nota: "))
                notas.append(nota)

            alunos[nome] = notas

            print("Aluno cadastrado!")

        else:
            print("Esse aluno ja esta cadastrado.")


    elif opcao == 2:

        nome = input("Digite o nome do aluno que deseja remover: ")

        if nome in alunos:
            alunos.pop(nome)
            print("Aluno removido!")
        else:
            print("Aluno nao encontrado.")


    elif opcao == 3:

        for nome in alunos:

            notas = alunos[nome]
            soma = 0

            for nota in notas:
                soma += nota

            media = soma / 4

            print("Aluno:", nome)
            print("Media:", media)

    elif opcao == 4:

        if len(alunos) > 0:

            maior_media = 0
            aluno_maior = ""

            for nome in alunos:

                notas = alunos[nome]
                soma = 0

                for nota in notas:
                    soma += nota

                media = soma / 4

                if media > maior_media:
                    maior_media = media
                    aluno_maior = nome

            print("Aluno com maior media:", aluno_maior)
            print("Maior media:", maior_media)

        else:
            print("Nao existem alunos cadastrados.")

    elif opcao == 5:

        if len(alunos) > 0:

            for nome in alunos:

                notas = alunos[nome]
                soma = 0

                for nota in notas:
                    soma += nota

                media = soma / 4

                print("\nNome:", nome)
                print("Notas:", notas)
                print("Media:", media)

        else:
            print("Nao existem alunos cadastrados.")

    elif opcao == 6:
        print("Encerrando o sistema...")

    else:
        print("Opcao invalida!")
