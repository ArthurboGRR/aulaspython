Vconsumo = float(input("Digite o valor do seu consumo em kWh: "))
Tarifa = input("Digite se utiliza tarifa(S para sim ou N para não) ")
faixa1 = Vconsumo < 100

if Vconsumo <= 100:
    faixa = 0.65
elif Vconsumo <= 200:
    faixa = (100*0.65) + ((Vconsumo-100) * 0.8)
else:
    faixa = (100*0.65) + ((Vconsumo-100) * 0.8) + ((Vconsumo-200)*0.95)

if Tarifa == "S" and Vconsumo <= 200:
    desconto = 0.15
    valorfinal = faixa * desconto
elif Vconsumo > 300:
    taxa = 1.08

print(f"Seu consumo é de{Vconsumo}")
print(f"O Valor da energia é de{faixa}")
print(f"O desconto é de: {desconto}")
print(f"O valor da taxa é: {taxa}")
print(f"O desconto é de: {desconto}")

