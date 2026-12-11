class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        print(f"Sou {self.nome} e tenho {self.idade} anos.")


class Aluno(Pessoa):
    def __init__(self, nome, idade, matricula, nota):
        super().__init__(nome, idade)
        self.matricula = matricula
        self.nota = nota

    def apresentar(self):
        print(
            f"Sou o aluno {self.nome}, tenho {self.idade} anos, "
            f"minha matrícula é {self.matricula} e minha nota é {self.nota}."
        )


class Professor(Pessoa):
    def __init__(self, nome, idade, disciplina, salario):
        super().__init__(nome, idade)
        self.disciplina = disciplina
        self.salario = salario

    def apresentar(self):
        print(
            f"Sou o professor {self.nome}, tenho {self.idade} anos, "
            f"ensino {self.disciplina} e meu salário é R$ {self.salario}."
        )


class Coordenador(Pessoa):
    def __init__(self, nome, idade, setor, salario):
        super().__init__(nome, idade)
        self.setor = setor
        self.salario = salario

    def apresentar(self):
        print(
            f"Sou o coordenador {self.nome}, tenho {self.idade} anos, "
            f"coordeno o setor de {self.setor} e meu salário é R$ {self.salario}."
        )


membrosEscola = [
    Aluno("Ana", 16, "A2026", 9.5),
    Professor("Marcos", 38, "Matemática", 4500.00),
    Coordenador("Luciana", 45, "Ensino Médio", 6000.00),
]

for membro in membrosEscola:
    membro.apresentar()
