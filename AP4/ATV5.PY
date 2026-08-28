inicio = 1
soma = 0

while inicio <= 8:
    tempo = float(input("Tempo de resposta em ms: "))
    while tempo < 0:
        tempo = float(input("Digite novamente em um valor positivo: "))
    soma = soma + tempo
    media = soma/inicio
    inicio = inicio + 1
print(media)
    