
a = 48
b = 18


def mdc(a, b):

    if b == 0:
        return a

    return mdc(b, a % b)


resultado = mdc(a, b)

print(resultado)
