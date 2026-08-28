n = int(input("Digite um número para ser o limite: "))
soma = 0
while n < 0:
    n = int(input("Digite novamente em um valor positivo: "))
while n > 0:
    if n % 3 == 0:
        soma = soma + n
        print (n)    
    n = n - 1
print(soma)