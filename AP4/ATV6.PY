percent = float(input("Digite o percentual de água armazenado(De 0 a 100): "))
while percent < 0 or percent > 100:
    percent = float(input("Digite novamente um valor entre 0 de 100: "))
if percent < 25:
    print("Nível baixo.")
elif percent >= 25 and percent <= 80:
    print("Nível adequado")
else:
    print("Nível alto")
