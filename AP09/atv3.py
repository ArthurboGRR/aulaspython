valor = float(input("Digite o valor da venda: "))

def calcular_comissao(valor_venda):
    valor_venda = valor_venda * 0.05
    return valor_venda

valor = calcular_comissao(valor)
print("Comissão de: ", valor)