class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario
    def calcularPagamento(self):
        return

class CLT(Funcionario):
    def __init__(self, nome, salario):
        super().__init__(nome, salario)
    def calcularPagamento(self):
        self.salario = self.salario - (self.salario * (10 / 100))
        return self.salario
    
class PJ(Funcionario):
    def __init__(self, nome, salario):
        super().__init__(nome, salario)
    def calcularPagamento(self):
        self.salario = self.salario + (self.salario * (15 / 100))
        return self.salario

clt = CLT("Júlio", 1000)
print("Júlio recebeu", clt.calcularPagamento(), "reais.")

pj = PJ("Gabriel", 1000)
print("Gabriel recebeu", pj.calcularPagamento(), "reais.")