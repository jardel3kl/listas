codigo = input("Codigo do cliente: ")

arquivo = open("clientes.txt", "r")
clientes = arquivo.readlines()
arquivo.close()

encontrou = False

for linha in clientes:
    dados = linha.strip().split(";")

    if dados[0] == codigo:
        encontrou = True

if encontrou == True:
    num_doc = input("Numero do documento: ")
    valor = input("Valor: ")
    data_emissao = input("Data de emissao: ")
    data_vencimento = input("Data de vencimento: ")

    arquivo = open("recebimentos.txt", "a")
    arquivo.write(num_doc + ";" + valor + ";" + data_emissao + ";" + data_vencimento + ";" + codigo + "\n")
    arquivo.close()

    print("Recebimento cadastrado")
else:
    print("Cliente nao encontrado")
