lista = []
for i in range(7):
    num = int(input("Digite um número"))
    lista.append(num)
    
maior = lista[0]
menor = lista[0]
mm = 0
nn = 0

for n in range(len(lista)):
    if lista[n] > maior:
        maior = lista[n]
        mm = n
    elif lista[n] < menor:
        menor = lista[n]
        nn = n


print("Maior = ", maior)
print("Lugar maior = ", mm)
print("Menor = ", menor)
print("Lugar menor = ", nn)