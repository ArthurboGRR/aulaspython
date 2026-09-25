num = int(input("Digite um número: "))
pori = num % 2

if num < 0 and pori == 0:
    print("Número negativo e par")
elif num < 0 and pori == 1:
    print("Número negativo e ímpar")
elif num > 0 and pori == 0:
    print("Número positivo e par")
elif num > 0 and pori == 1:
    print("Número positivo e ímpar")
else:
    print("O número é 0")