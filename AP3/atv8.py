Vcompra = float(input("Digite o valor da compra: "))
Distancia = float(input("Digite a distância em km: "))
Tipo = input("Digite o tipo da compra(S para expressa ou N para normal) ")


if Vcompra >= 200 and Tipo == "N":
    frete = 0
elif Distancia <= 5:
    frete = 8
elif Distancia > 5:
    frete = 15
else:
    frete = 25

if Tipo == "S":
    frete = frete + 12
total = Vcompra + frete
print(f"Valor da compra é: R$ {Vcompra}")
print(f"Valor do frete é: R$ {frete}")
print(f"Valor total é: R$ {total}")
