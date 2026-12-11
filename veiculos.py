class Veiculo:
    def __init__(self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano

    def exibirInfo(self, marca, modelo, ano):
        print(marca, modelo, ano)
        return (marca, modelo, ano)


class Carro(Veiculo):
    def __init__(self, marca, modelo, ano, quantidadePortas):
        super().__init__(marca, modelo, ano)
        self.quantidadePortas = quantidadePortas

    def exibirInfo(self, marca, modelo, ano, quantidadePortas):
        print(marca, modelo, ano, quantidadePortas)
        return (marca, modelo, ano, quantidadePortas)

class Moto(Veiculo):
    def __init__(self, marca, modelo, ano, cilindradas):
        super().__init__(marca, modelo, ano)
        self.cilindradas = cilindradas

    def exibirInfo(self, marca, modelo, ano, cilindradas):
            print(marca, modelo, ano, cilindradas)
            return (marca, modelo, ano, cilindradas)

class Caminhao (Veiculo):
    def __init__(self, marca, modelo, ano, capacidadeCarga):
        super().__init__(marca, modelo, ano)
        self.capacidadeCarga = capacidadeCarga

    def exibirInfo(self, marca, modelo, ano, capacidadeCarga):
            print(marca, modelo, ano, capacidadeCarga)
            return (marca, modelo, ano, capacidadeCarga)

carro = Carro("Ford", "Fusion", "2010,", "4 portas")
carro.exibirInfo("Ford", "Fusion", "2010,", "4 portas")

moto = Moto("Honda", "CG", "2008,", "160cc")
moto.exibirInfo("Honda", "CG", "2008,", "160cc")

caminhao = Caminhao("Scania", "G380", "2010,", "2500kg")
caminhao.exibirInfo("Scania", "G380", "2010,", "2500kg")

