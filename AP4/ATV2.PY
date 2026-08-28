limite = int(input("Qual o limite do seu plano atual em GB: "))
consumo = int(input("Qual o seu consumo atual em GB: "))
extrato = limite - consumo
faltante = consumo - limite

if consumo <= limite:
    print(f"Você ainda está dentro do plano! E lhe restam {extrato}GB!")
else:
    print(f"Pacote excedido! {faltante}GB foram usados além do permitido!")

