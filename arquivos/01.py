arquivo = open("clientes.txt", "w")
arquivo.write("Cod_Cli;Nome;Endereco;Fone")
arquivo.close()

arquivo = open("recebimentos.txt", "w")
arquivo.write("Num_doc;Valor_doc;Data_Emissao;Data_Vencimento;Cod_Cli")
arquivo.close()

print("Arquivos criados")