class Pagamento:
    def __init__(self, mensagem):
        self.mensagem = mensagem
    def processarPagamento(self):
        return(self.mensagem)

class PagamentoPix(Pagamento):
    def __init__(self, mensagem):
        super().__init__(mensagem)
    def processarPagamento(self):
        self.mensagem = "Você efetuou um PIX."
        return(self.mensagem)

class PagamentoCartao(Pagamento):
    def __init__(self, mensagem):
        super().__init__(mensagem)
    def processarPagamento(self):
        self.mensagem = "Pagamento realizado com seu cartão."
        return(self.mensagem)

class PagamentoBoleto(Pagamento):
    def __init__(self, mensagem):
        super().__init__(mensagem)
    def processarPagamento(self):
        self.mensagem = "Você pagou com um boleto."
        return(self.mensagem)

pix = PagamentoPix("msg")
print(pix.processarPagamento())

cartao = PagamentoCartao("msg")
print(cartao.processarPagamento())

boleto = PagamentoBoleto("msg")
print(boleto.processarPagamento())

        