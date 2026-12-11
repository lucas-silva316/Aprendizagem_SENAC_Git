item = float(input("Quanto você vai pagar por este item?: "))
desconto = float(input("Qual o desconto (em porcentagem) do seu cupom?: "))

def descontar(item, desconto):

    descontar = item - (item * (desconto / 100))

    return (descontar)

print("Preço a pagar: ",descontar(item, desconto))