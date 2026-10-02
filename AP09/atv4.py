valor = float(input("Digite o valor do produto: "))
desc = float(input("Digite a porcentagem do desconto(em decimal): "))

def calculo_valor_final(valor_produto, desconto):
        desconto = desconto*valor_produto
        valor_produto = valor_produto - desconto
        return valor_produto
valor = calculo_valor_final(valor, desc)
print(valor)