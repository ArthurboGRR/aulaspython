lista = []
for i in range(8):
    pal = (input("Digite uma palavra: "))
    lista.append(pal)

for c in range(len(lista)-1, -1, -1):
    print(lista[c])
