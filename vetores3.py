lista = [9, 5, 3, 7, 7, 1, 4]

moda = 0

for i in range(lista[0]):
    if lista.count(i) > lista.count(moda):
        moda = i

print(lista)
print("A moda na lista é:",moda)