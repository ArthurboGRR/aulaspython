N = int(input("Digite um número inteiro positivo: "))
contagem = 1
quadrado = 0
for valor in range(1, N + 1):
    quadrado = valor * valor
    print(f"{contagem} - {quadrado}")