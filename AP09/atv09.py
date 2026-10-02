def gerar_resumo_correcao(nota):
    def calcular_situacao(nota):
        if nota >= 70:
            return  print("Aprovado")
        elif nota >= 50:
            return print("Recuperação")
        else:
            return print("Reprovado")
        
    def classificar_desempenho(nota):
        if nota >= 90:
            return  print("Excelente")
        elif nota >= 70:
            return print("Bom")
        elif nota >= 60:
            return print("Regular")
        else:
            return print("Insuficiente")
        
    return calcular_situacao(nota), classificar_desempenho(nota)
nota = int(input("Digite sua nota:"))
gerar_resumo_correcao(nota)