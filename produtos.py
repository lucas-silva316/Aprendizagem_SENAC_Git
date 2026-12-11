class Produtos:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco
    def calcularPreçoFinal(self):
        return

class ProdutoFisico(Produtos):
    def __init__(self, nome, preco, peso):
        super().__init__(nome, preco)
        self.peso = peso

    def calcularPreçoFinal(self):
        precoFinal = self.preco + (self.preco * 10/100)
        return(f"{self.nome} custa {precoFinal} reais. Seu peso é: {self.peso}")
    
class ProdutoDigital(Produtos):
    def __init__(self, nome, preco, tamanhoArquivo):
        super().__init__(nome, preco)
        self.tamanhoArquivo = tamanhoArquivo

    def calcularPreçoFinal(self):
        precoFinal = self.preco + (self.preco * 5/100)
        return (f"{self.nome} custa {precoFinal} reais. Seu tamanho é: {self.tamanhoArquivo}")

whey = ProdutoFisico("Whey Protein", 110, "1kg")
gta6 = ProdutoDigital("GTA 6", 500, "300gb")

produtos = [whey, gta6]

for i, produto in enumerate(produtos):
    if i == 0:
        print(whey.calcularPreçoFinal())
    elif i == 1:
        print(gta6.calcularPreçoFinal())