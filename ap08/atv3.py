listap = []
listai = []
par = 0
impar = 0
for i in range(10):
    num = int(input("Digite um valor inteiro: "))
    if num % 2 == 0:
        par = par + 1
        listap.append(num)
    else:
        impar = impar + 1
        listai.append(num)
print("Quantidade de números pares: ", par)
print("Quantidade de números ímpares: ", impar)
print("Pares: ", listap)
print("Impares: ", listai)

