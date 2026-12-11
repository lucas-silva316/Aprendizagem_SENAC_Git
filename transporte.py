class Transporte:
    def __init__(self, capacidade, velocidade_maxima):
        self.capacidade = capacidade
        self.velocidadeMaxima = velocidade_maxima

    def iniciarViagem(self):
        return
    def realizarViagem(self):
        return "teste"

class Onibus(Transporte):
    def iniciarViagem(self):
        print(
            f"O ônibus iniciou a viagem pela estrada com capacidade para "
            f"{self.capacidade} passageiros e velocidade máxima de "
            f"{self.velocidadeMaxima} km/h."
        )
    def realizarViagem(self):
        print(f"O ônibus parou na rodoviária e deixou seus {self.capacidade} passageiros por lá.")


class Aviao(Transporte):
    def iniciarViagem(self):
        print(
            f"O avião decolou com capacidade para {self.capacidade} passageiros "
            f"e velocidade máxima de {self.velocidadeMaxima} km/h."
        )
    def realizarViagem(self):
        print(f"O avião pousou no local destinado e deixou seus {self.capacidade} passageiros.")

class Navio(Transporte):
    def iniciarViagem(self):
        print(
            f"O navio partiu pelo mar com capacidade para {self.capacidade} "
            f"passageiros e velocidade máxima de {self.velocidadeMaxima} km/h."
        )
    def realizarViagem(self):
        print(f"O navio chegou ao seu destino e deixou todos os {self.capacidade} passageiros em segurança.")

onibus = Onibus(40, 80)
onibus.iniciarViagem()
aviao = Aviao(60, 800)
aviao.iniciarViagem()
navio = Navio(200, 300)
navio.iniciarViagem()

onibus.realizarViagem()
aviao.realizarViagem()
navio.realizarViagem()

