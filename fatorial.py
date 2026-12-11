numero = int(input("Digite um número para descobrir seu número fatorial:"))
fatorial = 1

for numero in range(1, numero + 1):
    fatorial *= numero

print(f"O fatorial de {numero} é: {fatorial}")