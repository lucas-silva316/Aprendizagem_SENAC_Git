class Animal:
    def __init__(self, nome, idade):
      self.nome = nome
      self.idade = idade

    def emitirSom(self):
       print((self.nome),"está emitindo um som.")

class Cachorro(Animal):
    def emitirSom(self):
        print((self.nome),"está emitindo um som.")
        print("Au Au!")

class Gato(Animal):
    def emitirSom(self):
        print((self.nome),"está emitindo um som.")
        print("Miau!")

class Calopsita(Animal):
    def emitirSom(self):
        print((self.nome),"está emitindo um som.")
        print("Chau!")

cachorro = Cachorro("Cérbero", 2)
cachorro.emitirSom()

gato = Gato("Tito", 3)
gato.emitirSom()

calopsita = Calopsita("Gigica", 1)
calopsita.emitirSom()

