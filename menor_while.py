def descobrirMenor(listaNumeros):
    menor = listaNumeros[0]
    index = 1 

    while index < len(listaNumeros):
        if listaNumeros[index] < menor:
            menor = listaNumeros[index]

        index = index + 1
        
    return menor
numeros = [7, 6, 23, 13, 4, 9]
print(descobrirMenor(numeros))