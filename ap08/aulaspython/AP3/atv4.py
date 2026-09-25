Sdisponivel = float(input("Digite o valor disponível na sua conta: "))
Vcompra = float(input("Digite o valor da sua compra: "))
Saldofinal = Sdisponivel - Vcompra
Saldofaltante = Vcompra - Sdisponivel

if Sdisponivel >= Vcompra:
    print(f"Compra aprovada! \n Saldo restante: R$ {Saldofinal} ")
else:
    print(f"Compra recusada! \n Saldo que falta: R$ {Saldofaltante}")