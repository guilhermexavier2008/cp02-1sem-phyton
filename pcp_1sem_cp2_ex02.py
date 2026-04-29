#Pedindo os valores ao usuário
A = float(input('Digite o valor do primeiro lado: '))
B = float(input('Digite o valor do segundo lado: '))
C = float(input('Digite o valor do terceiro lado: '))

#Colocando em ordem descrescente os lados apenas com IF
if C > B:
    C, B = B, C
if B > A:
    B, A = A, B
if C > B:
    C, B = B, C

#Identificando se forma triângulo e qual seu tipo
if A >= B + C:
    print('NÃO FORMA TRIÂNGULO.')
else:
    if A**2 == B**2 + C**2:
        print('TRIÂNGULO RETÂNGULO.')
    elif A**2 > B**2 + C**2:
        print('TRIÂNGULO OBTUSÂNGULO.')
    elif A**2 < B**2 + C**2:
        print('TRIÂNGULO ACUTÂNGULO.')
    if A == B and B == C:
        print('TRIÂNGULO EQUILÁTERO.')
    elif (A == B and B != C) or (B == C and C != A) or (C == A and A != B):
        print('TRIÂNGULO ISÓCELES.')


