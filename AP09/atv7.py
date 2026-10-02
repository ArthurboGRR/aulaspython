def classificar_desempenho(nota):
    if nota >= 90:
        return  print("Excelente")
    elif nota >= 70:
        return print("Bom")
    elif nota >= 60:
        return print("Regular")
    else:
        return print("Insuficiente")

nota = int(input("Digite sua nota:"))
classificar_desempenho(nota)