
def calcularMedia(lista):
    media = lista[0]
    for numeros in lista:
        numeros = sum(lista)
        media = (numeros) / len(lista)
        return media
    
numerosInteiros = int(input("Digite a quantidade de números inteiros que deseja na lista: "))
listaInteiros = []
for numero in range(numerosInteiros):
    listaInteiros.append(int(input("Digite os seus números para calcularmos a média: ")))

print(calcularMedia(listaInteiros))

