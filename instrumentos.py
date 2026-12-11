class Instrumento:

    def __init__(self):
        pass

    def tocar(self):
        return ("O instrumento está emitindo sons.")

class Violao(Instrumento):

    def tocar(self):
        return ("O violão está tocando.")

class Piano(Instrumento):

    def tocar(self):   
        return ("O piano está tocando.")

class Bateria(Instrumento):

    def tocar(self):   
        return ("A bateria está tocando.")

violao = Violao()

piano = Piano()

bateria = Bateria()

instrumentos = [violao, piano, bateria]

for i, instrumento in enumerate(instrumentos):
    if i == 0:
        print(violao.tocar())
    elif i == 1:
        print(piano.tocar())
    elif i == 2:
        print(bateria.tocar())
