class Funcionario:
    def __init__(self, nome, funcao, salarioMin, valorHoraExtra):
        self.nome = nome
        self.funcao = funcao
        self.salarioMin = salarioMin
        self.valorHoraExtra = valorHoraExtra

    def calcularSalario(self, salarioMin, valorHoraExtra, quantidadeHoraExtra):
        return salarioMin + (valorHoraExtra * quantidadeHoraExtra)

class Gerente(Funcionario):
    def calcularSalario(self, salario, quantidadeHoraExtra):
        valorHoraTrabalhada = 25
        bonusFuncao = 1500
        salario = self.salarioMin + bonusFuncao
        self.valorHoraExtra = valorHoraTrabalhada * 1.5

        return quantidadeHoraExtra * valorHoraTrabalhada * 1.5 + salario

#        if quantidadeHoraExtra > 0:
#            return salario + (self.valorHoraExtra * quantidadeHoraExtra)
#        else:
#            return salario

class Desenvolvedor(Funcionario):
    def calcularSalario(self, salario, quantidadeHoraExtra):
        valorHoraTrabalhada = 20
        bonusFuncao = 1000
        salario = self.salarioMin + bonusFuncao
        self.valorHoraExtra = valorHoraTrabalhada * 1.5

        return quantidadeHoraExtra * valorHoraTrabalhada * 1.5 + salario

#        if quantidadeHoraExtra > 0:
#            return salario + (self.valorHoraExtra * quantidadeHoraExtra)
#        else:
#            return salario


funcionario1 = Gerente("Júlio", "Gerente", 3000, 0)
salario = funcionario1.calcularSalario(3000, 0)
print(salario)

funcionario2 = Desenvolvedor("João", "Desenvolvedor", 3000, 0)
salario2 = funcionario2.calcularSalario(3000, 0)
print(salario2)

funcionarios = [
    funcionario1,
    funcionario2
] 
print(funcionarios)