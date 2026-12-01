codigo = input("Codigo do cliente que deseja excluir: ")

arquivo = open("clientes.txt", "r")
clientes = arquivo.readlines()
arquivo.close()

novos_clientes = []

for linha in clientes:
    dados = linha.strip().split(";")

    if dados[0] != codigo:
        novos_clientes.append(linha)

arquivo = open("clientes.txt", "w")
for linha in novos_clientes:
    arquivo.write(linha)
arquivo.close()

arquivo = open("recebimentos.txt", "r")
recebimentos = arquivo.readlines()
arquivo.close()

novos_recebimentos = []

for linha in recebimentos:
    dados = linha.strip().split(";")

    if dados[4] != codigo:
        novos_recebimentos.append(linha)

arquivo = open("recebimentos.txt", "w")
for linha in novos_recebimentos:
    arquivo.write(linha)
arquivo.close()

print("Cliente e recebimentos excluidos!")
