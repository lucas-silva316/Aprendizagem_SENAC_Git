class Pessoas:
    def __init__(self, nome, idade, cpf):
        self.nome = nome
        self.idade = idade
        self.cpf = cpf

    def cozinhar(self, preparar):
        print(f"Parabéns, {self.nome} você preparou um strogonoff")
        return preparar

    def apresentacao(self, saudar):
        print(f"Olá, eu sou {self.nome}.")
        return saudar
    
    
pessoa1 = Pessoas(input("Digite seu nome: "),input("Digite sua idade: "), input("Digite os últimos 3 dígitos do seu CPF: "))

pessoa1.apresentacao("oi")
pessoa1.cozinhar("strogonoff")








