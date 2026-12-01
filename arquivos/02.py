codigo = input("Codigo do cliente: ")
nome = input("Nome: ")
endereco = input("Endereco: ")
fone = input("Telefone: ")

arquivo = open("clientes.txt", "a")
arquivo.write(codigo + ";" + nome + ";" + endereco + ";" + fone + "")
arquivo.close()

print("Cliente cadastrado")
