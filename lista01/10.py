# 10 - Decodificador de Sinais de Satélite: Um satélite envia pacotes de dados como uma
# lista de bits (0s e 1s). Um pacote de informação válido é sempre sinalizado pelo padrão
# exato de um 1 seguido imediatamente por dois 0s.
# Retorno exigido: O número total de pacotes válidos detectados e uma lista de
# índices marcando onde cada pacote válido começa.sinais = [1,0,0,1,1,0,0,1,0,0]

sinais = [1,0,0,1,1,0,0,1,0,0]

indices = []
qtde_pacotes = 0

for i in range(len(sinais) - 2):
    if sinais[i] == 1 and sinais[i+1] == 0 and sinais[i+2] == 0:
        qtde_pacotes += 1
        indices.append(i)

print(qtde_pacotes)
print(indices)