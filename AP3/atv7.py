nota1 = float(input("Digite a nota da sua primeira prova de 0 a 100: "))
nota2 = float(input("Digite a nota da sua segunda prova de 0 a 100: "))
media = (nota1 + nota2)/2

percfreq = float(input("Digite seu percentual de frequência: "))

if percfreq < 0 or percfreq > 1:
    print("Digite o percentual em casas decimais, ex 50% = 0.5")

else:
    if media >= 60 and percfreq >= 0.75:
        print("Aprovado!")
    elif percfreq < 0.75:
        print("Reprovado por frequência.")
    else:
        print("Reprovado por nota.")
    print(f"Sua média de nota é: {media}")
