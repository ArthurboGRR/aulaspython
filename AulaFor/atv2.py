limite = int(input("Digite o limite para o programa:"))
contagem = 0
quadrado_par = 0
quant_par = 0

for numero in range(1, limite + 1):
    if numero % 2 == 0:
        quant_par = quant_par + 1
        quadrado_par = quadrado_par + numero * numero

print(quadrado_par, quant_par)