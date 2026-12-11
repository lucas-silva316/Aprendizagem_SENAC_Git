numerosLidos = int(input("Quantos números serão lidos? "))
lista = []
for numero in range(numerosLidos):
    lista.append(int(input()))
numerosProcurados = int(input("Qual o número a procurar? "))
if numerosProcurados in lista:
    print(numerosProcurados, "pertence à lista")
else:
    print (numerosProcurados, "não pertence à lista")