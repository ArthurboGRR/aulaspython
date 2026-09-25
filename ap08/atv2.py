lista = []
for i in range(6):
    num = float(input("Digite um valor real: "))
    lista.append(num)
soma = sum(lista)
media = soma / 6
print(soma)
print(media)