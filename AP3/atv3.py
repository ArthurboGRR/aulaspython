precoingresso = float(input("Digite o preço normal do ingresso: "))
desc = float(input("Digite o valor de desconto: "))

vdesc = precoingresso * (desc / 100)
vfinal = precoingresso - vdesc

print(f"O valor de desconto é: R$ {vdesc}")
print(f"O valor final é: R$ {vfinal}")