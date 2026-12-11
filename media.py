# A média precisa ser igual ou maior que sete para a aprovação.
alunoNotaUm = float(input("Digite a primeira nota do aluno: "))
alunoNotaDois = float(input("Digite a segunda nota do aluno: "))

mediaAluno = (alunoNotaUm + alunoNotaDois) / 2
    

if (mediaAluno >= 7): 
    print("O aluno foi aprovado")
else: 
    print("O aluno foi reprovado")