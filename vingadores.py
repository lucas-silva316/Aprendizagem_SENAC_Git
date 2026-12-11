avengers = ["Homem de Ferro", "Capitão América", "Thor", "Hulk", "Viúva Negra", "Gavião Arqueiro"]
print(avengers)

print("Um novo herói chegou. Ele é:")
avengers.append("Homem Aranha")
print(avengers[6])

print("O Thor está nessa posição:")
print(avengers.index("Thor"))

print("Infelizmente, perdemos 2 heróis na batalha:")
print(avengers.pop(0))
print(avengers.pop(3))

print("Mais um chegou para ajudar, ele é:")
avengers.insert(1, "Professor Xavier")
print(avengers[1])

print(avengers)