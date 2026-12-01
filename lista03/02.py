salarios = [2500.0, 3200.0, 1800.0, 4500.0, 2100.0]

salarios[2] = 2300.0

buscar = float(input("Digite o salario que deseja procurar: "))

if buscar in salarios:
    salarios.remove(buscar)
    print("Salario encontrado e removido.")
else:
    print("Salario nao encontrado.")

removido = salarios.pop()

print("Ultimo salario removido:", removido)
print("Lista atualizada:", salarios)