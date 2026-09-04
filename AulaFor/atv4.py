N = int(input("Digite um número inteiro positivo: "))
positivo = 0
zero = 0
negativo = 0

for quant in range(1, N+1):
    numeros = int(input("Digite o primeiro numero "))
    if numeros == 0:
        zero = zero + 1
    elif numeros > 0:
        positivo = positivo + 1
    else:
        negativo = negativo + 1
print(f"A quatidade de números positivos é: {positivo},\n a de números 0 é de: {zero},\n e a de negativos é: {negativo}")