def classificar_desempenho(nota):
    if nota >= 90:
        return  print("Excelente")
    elif nota >= 70:
        return print("Bom")
    elif nota >= 60:
        return print("Regular")
    else:
        return print("Insuficiente")

def calcular_situacao(nota):
    if nota >= 70:
        return  print("Aprovado")
    elif nota >= 50:
        return print("Recuperação")
    else:
        return print("Reprovado")

alunos = 0
while alunos < 3:
    nome = input("Digite seu nome: ")
    nota = int(input("Digite sua nota: "))
    if nota < 0 or nota > 100:
        print("Nota inválda!")
    else:
        print("Aluno: ", nome)
        print("Nota: ", nota)
        classificar_desempenho(nota)
        calcular_situacao(nota)
    alunos = alunos +1