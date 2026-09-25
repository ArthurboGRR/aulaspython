precoingresso = float(input("Digite o preço normal do ingresso: "))
idade = int(input("Digite sua idade: "))

if idade < 12:
    desc = 0.5
elif idade <= 17:
    desc = 0.3
elif idade <= 59:
    desc = 0
else: 
    desc = 0.4
vdesc = precoingresso * desc
vfinal = precoingresso - vdesc

print(f"O percentual desconto é: R$ {desc}")
print(f"O valor de desconto é: R$ {vdesc}")
print(f"O valor final é: R$ {vfinal}")