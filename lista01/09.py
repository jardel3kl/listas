# # 9- Escala Crítica de Plantão Médico: Um hospital fornece uma lista onde cada elemento
# # é uma sublista com os dias do mês em que um médico específico pode trabalhar. O
# # diretor quer saber qual é o dia do mês que tem a menor cobertura de profissionais.
# # Retorno exigido: O dia (número) com a menor quantidade de médicos
# # disponíveis e uma lista com os índices (IDs) dos médicos que farão plantão
# # nesse dia crítico.
mes = [[4,10,20],[30,2,5],[9,8,2]]

dias_unicos = []
qtde_medico = []
medicos_do_dia = []

for dias in mes:
    for dia in dias:
        if dia not in dias_unicos:
            dias_unicos.append(dia)

for dia_atual in dias_unicos:
    indice_medico = []
    for indice, dias in enumerate(mes):
        for dia in dias:
            if dia == dia_atual:
                indice_medico.append(indice)

    qtde_medico.append(len(indice_medico))   
    medicos_do_dia.append(indice_medico)     

minimo = min(qtde_medico)
posicao = qtde_medico.index(minimo)          
print(dias_unicos[posicao])                  
print(medicos_do_dia[posicao])               

