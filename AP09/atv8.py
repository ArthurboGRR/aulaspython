def calcular_situacao(nota):
    if nota >= 70:
        return  print("Aprovado")
    elif nota >= 50:
        return print("Recuperação")
    else:
        return print("Reprovado")
    
nota = int(input("Digite sua nota:"))
calcular_situacao(nota)