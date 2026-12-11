class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario

    def mostrarDados(self, nome, salario):
        print(nome, salario)
        return nome, salario

class Gerente(Funcionario):
    def __init__(self, nome, salario, bonus):
        super().__init__(nome, salario)
        self.bonus = bonus

    def mostrarDados(self, nome, salario, bonus):
        print(nome, salario, bonus)
        return (nome, salario, bonus)

class Desenvolvedor(Funcionario):
    def __init__(self, nome, salario, linguagemProgramacao):
        super().__init__(nome, salario)
        self.linguagemProgramacao = linguagemProgramacao

    def mostrarDados(self, nome, salario, linguagemProgramacao):
        print(nome, salario, linguagemProgramacao)
        return (nome, salario, linguagemProgramacao)

gerente = Gerente("Marta", 5000, 1000)
gerente.mostrarDados("Marta,", "5000 reais,", "1000 reais")
dev = Desenvolvedor("Bruno", 3500, "Python")
dev.mostrarDados("Bruno,", "3500 reais,", "Python")