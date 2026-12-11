class Animal:
   # def __init__(self, nome):
   #   self.nome = nome

    def emitir_som(self):
       print("O animal está emitindo um som feroz.")

class Cachorro(Animal):
    def emitir_som(self):
      print("Au Au Au Auuu!")

class Gato(Animal):
    def emitir_som(self):
       print("Miau Miauu Miauuu")

class Papagaio(Animal):
    def emitir_som(self):
       print("Eitaaa!")

DrDolittle = [Cachorro(), Gato(), Papagaio()]

for animal in DrDolittle:
    animal.emitir_som()




        