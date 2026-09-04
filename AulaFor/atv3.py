N = int(input("Digite um número inteiro positivo: "))
fatorial = 1
resultado = 0

for number in range(1, N+1):
    fatorial = fatorial * number
    print(fatorial)
