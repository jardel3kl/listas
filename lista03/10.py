import numpy as np

notas = np.array([
    [5.0, 7.5, 6.0],
    [8.0, 9.0, 4.0],
    [3.5, 5.0, 6.5],
    [7.0, 6.0, 8.5]
])

media_alunos = np.mean(notas, axis=1)

media_avaliacoes = np.mean(notas, axis=0)

maior_avaliacao = np.argmax(media_avaliacoes)

notas[notas < 6.0] = 6.0

notas = np.delete(notas, 2, axis=1)

print("Media final de cada aluno:", media_alunos)
print("Medias das avaliacoes:", media_avaliacoes)
print("Avaliacao com maior media:", maior_avaliacao + 1)
print("Notas depois do reajuste e da remocao da ultima coluna:")
print(notas)