
pixels = [
    (255, 0, 0),
    (0, 0, 0),
    (100, 150, 200),
    (0, 0, 0),
    (255, 255, 255),
    (50, 50, 50)
]


def processar(pixels):

    imagem_nova = []
    qtde_pretos = 0

    for pixel in pixels:

        vermelho = pixel[0]
        verde = pixel[1]
        azul = pixel[2]

        media = (vermelho + verde + azul) // 3

        imagem_nova.append(media)

        if vermelho == 0 and verde == 0 and azul == 0:
            qtde_pretos += 1

    return imagem_nova, qtde_pretos


imagem, pretos = processar(pixels)

print(imagem)
print(pretos)
