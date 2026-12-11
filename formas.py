class FormaGeometrica:

    def calcularArea(self, area):
        self.area = area
        return self.area

class Quadrado(FormaGeometrica):
    def __init__(self, lado):
        self.lado = lado

    def calcularArea(self):
        self.area = self.lado * self.lado
        return self.area

class Retangulo(FormaGeometrica):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcularArea(self):
        self.area = self.base * self.altura
        return self.area
  
class Circulo(FormaGeometrica):
    def __init__(self, raio):
        self.raio = raio
    
    def calcularArea(self):
        pi = 3.14
        self.area = pi * (self.raio ** 2)
        return self.area
    
quadrado = Quadrado(4)
retangulo = Retangulo(6, 3)
circulo = Circulo(5)

formas = [quadrado, retangulo, circulo]

for indice, forma in enumerate(formas):
    if indice == 0:
        print("Área do quadrado:", forma.calcularArea())
    elif indice == 1:
        print("Área do retângulo:", forma.calcularArea())
    elif indice == 2:
        print("Área do círculo:", forma.calcularArea())