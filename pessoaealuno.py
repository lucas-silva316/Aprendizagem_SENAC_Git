class Pessoa:
    def __init__(self, nome, idade, cpf):
        self.nome = nome
        self.idade = idade
        self.cpf = cpf

class Aluno(Pessoa):
    def __init__(self, nome, idade, cpf):
        super().__init__(nome, idade, cpf)

    def exibirDados(self, nome, idade, cpf):
        print(nome, idade, cpf)
        return nome, idade, cpf


aluno1 = Aluno("Antônio", 15, 10332473945)
aluno1.exibirDados("Antônio,", "15 anos," , 10332473945)