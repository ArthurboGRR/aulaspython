pontos = int(input("Quantos pontos foram verificados? "))
inicio = 1
while pontos < 0:
    pontos = int(input("Digite novamente em um valor positivo: "))
while inicio <= pontos:
    print(inicio)
    inicio = inicio + 1
