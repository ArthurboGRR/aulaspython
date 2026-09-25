lista = []
listaaprov = []
aprov = 0
for i in range(10):
    num = float(input("Digite um valor real: "))
    lista.append(num)
    if num > 60:
        aprov = aprov + 1
        listaaprov.append(num)
soma = sum(lista)
media = soma / 10
print(media)
print(aprov)
print(listaaprov)