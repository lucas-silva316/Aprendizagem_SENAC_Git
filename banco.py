
class Usuarios:
    def __init__(self, nome, cpf, saldousuario):
        self.nome = nome
        self.cpf = cpf
        self.saldousuario = saldousuario

    def saldo(self):
    
        print("Saldo:", self.saldousuario)
        return self.saldousuario
    
    def deposito(self, valorDepositado):
        
        self.saldousuario = self.saldousuario + valorDepositado
        print("Seu novo saldo é: ",(self.saldousuario))
        
        return self.saldousuario
    
    def saque(self, valorSacado):
        
        if (valorSacado > self.saldousuario):
            print("Falha: o valor requisitado é superior ao saldo disponível.")
        else:
            self.saldousuario = self.saldousuario - valorSacado
            print("Seu novo saldo é: ",(self.saldousuario))
            return self.saldousuario

usuario1 = Usuarios(input("Digite seu nome: "), input("Digite os dois últimos digítos do seu CPF: "), saldousuario= 0)

while True:

    menu = int(input("O que você deseja fazer? 1(Checar saldo), 2(Depositar), 3(Sacar) ou 4(Sair): " ))

    if (menu == 1):
        usuario1.saldo()
    if (menu == 2):
        valorDepositado = float(input("Quanto você quer depositar?: "))
        usuario1.deposito(valorDepositado)
    if (menu == 3):
        valorSacado = float(input("Quanto você quer sacar?: "))
        usuario1.saque(valorSacado)
    if(menu == 4):
        break