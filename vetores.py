lista = [4,5,3,7,2,5,9]

repetido = 5

indices = []

for i in range(len(lista)):
    if lista[i] == repetido:
        indices.append(i)

print(indices)