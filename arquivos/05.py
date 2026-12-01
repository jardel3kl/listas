codigo = input("Codigo do cliente que deseja alterar: ")

arquivo = open("clientes.txt", "r")
clientes = arquivo.readlines()
arquivo.close()

novos_clientes = []
encontrou = False

for linha in clientes:
    dados = linha.strip().split(";")

    if dados[0] == codigo:
        encontrou = True

        nome = input("Novo nome: ")
        endereco = input("Novo endereco: ")
        fone = input("Novo fone: ")

        nova_linha = codigo + ";" + nome + ";" + endereco + ";" + fone + "\n"
        novos_clientes.append(nova_linha)
    else:
        novos_clientes.append(linha)

arquivo = open("clientes.txt", "w")
for linha in novos_clientes:
    arquivo.write(linha)
arquivo.close()

if encontrou == True:
    print("Cadastro alterado!")
else:
    print("Cliente nao encontrado!")
