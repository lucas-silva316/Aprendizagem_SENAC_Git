class Animais:
    def __init__(self, nome):
        self.nome = nome

    def comer(self):
        print((self.nome), "está se alimentando."),

class Cachorro(Animais):
    def latir(self):
        print("Au Au!")

class Gato(Animais):
    def miar(self):
        print("Miau!")

cachorro = Cachorro("Cérbero")
gato = Gato("Pantera")

cachorro.comer()
cachorro.latir()

gato.comer()
gato.miar()
        