nota1 = float(input("Digite a sua primeira nota: "))
nota2 = float(input("Digite a sua segunda nota: "))
peso1 = float(input("Digite o primeiro peso: "))
peso2 = float(input("Digite o segundo peso: "))

def mediaPonderada(nota1, nota2, peso1, peso2):

    mediaPonderada = (nota1 * peso1 + nota2 * peso2) / (peso1 + peso2)

    return mediaPonderada
print(mediaPonderada(nota1, nota2, peso1, peso2))