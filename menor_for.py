def descobrirMenor(listaNumeros):
    menor = listaNumeros[0]

    for numero in listaNumeros:
        if numero < menor:
            menor = numero

    return menor

numeros = [10, 5, 2, 8, 15, 3, -15, -47]
print(descobrirMenor(numeros))
