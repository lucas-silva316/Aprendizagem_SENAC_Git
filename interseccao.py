A = [5, 6, 2, 7, 3, 9]
B = [5, 2, 8, 1, 4, 9]

interseccao = []

for i in range(A[0]):
    if A[i] in B:
        interseccao.append(A[i])

print(A)
print(B)
print(interseccao)