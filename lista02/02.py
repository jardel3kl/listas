
filmes = [
    ("Clube da Luta", 1999, "Drama", 8.8),
    ("Whiplash", 2014, "Drama", 8.5),
    ("Taxi Driver", 1976, "Drama", 8.2),
    ("O Poderoso Chefão", 1972, "Drama", 9.2)
]

genero_alvo = "Drama"
nota_corte = 8.0


def filtrar_filmes(filmes, genero_alvo, nota_corte):

    filmes_aprovados = []
    filmes_filtrados = []

    for filme in filmes:

        titulo = filme[0]
        ano = filme[1]
        genero = filme[2]
        nota = filme[3]

        if genero == genero_alvo and nota >= nota_corte:
            filmes_aprovados.append(titulo)
            filmes_filtrados.append(filme)

    filme_antigo = filmes_filtrados[0]

    for filme in filmes_filtrados:
        if filme[1] < filme_antigo[1]:
            filme_antigo = filme

    mais_antigo = (filme_antigo[0], filme_antigo[1])

    return filmes_aprovados, mais_antigo


aprovados, antigo = filtrar_filmes(filmes, genero_alvo, nota_corte)

print("Filmes aprovados:", aprovados)
print("Filme mais antigo:", antigo)
