# Só é primo se houver apenas 2 divisores
limiarIntervalo = 780
primosFound = []

for numero in range(2, limiarIntervalo + 1):
    primo = True

    for divisor in range(2, numero):
        if numero % divisor == 0:
            primo = False
            break

    if primo:
        primosFound.append(numero)

print(primosFound)