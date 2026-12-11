class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo
    def depositar(self):
        return
    def sacar(self):
        return

class ContaCorrente(ContaBancaria):
    def __init__(self, titular, saldo, valorSacado):
        super().__init__(titular, saldo)
        self.valorSacado = valorSacado

    def sacar(self):
            
        if (self.valorSacado > self.saldo):
            print("Falha: o valor requisitado é superior ao saldo disponível.")

        elif (self.valorSacado > 500):
            print("Falha: o valor requisitado é superior ao limite estabelecido. (R$500,00)")
            
        else:
            self.saldo = self.saldo - self.valorSacado
            
            return "Seu novo saldo é: ",(self.saldo)
        
class ContaPoupanca(ContaBancaria):
    def __init__(self, titular, saldo, valorDepositado):
        super().__init__(titular, saldo)
        self.valorDepositado = valorDepositado
    def depositar(self):
        
        self.saldo = self.saldo + self.valorDepositado
        return ("Seu novo saldo é: ",(self.saldo))
        
    def renderJuros(self, juros):
        juros = self.saldo * (1/100) / 100
        
        return ("Juros adicionados. Seu novo saldo é: ", self.saldo + juros)

usuario1 = ContaPoupanca("Lucas", 0, 20)
print(usuario1.depositar())
usuario2 = ContaCorrente("Roberto", 40, 15)
print(usuario2.sacar())

