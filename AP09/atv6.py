def nota_valida(nota):
    if nota < 0 or nota > 100:
        nota = False
    else:
        nota = True
    return nota
nota = float(input("Digite sua nota: "))
print(nota_valida(nota))