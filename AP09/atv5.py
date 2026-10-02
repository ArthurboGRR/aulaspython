def exibircabecalho():
        print("Sistema: Int Algoritmos")
def nomecliente():
        nomeclient = input("Digite o seu nome, cliente:")
        print("Cliente:", nomeclient)
        
def calculo(valor_venda, desconto):
        desconto = valor_venda*desconto
        valor_venda = valor_venda - desconto
        return valor_venda

def comissiones(valor_venda, comissao):
        comissao = valor_venda *comissao
        return comissao

exibircabecalho()
nomecliente()

valor = float(input("Digite o valor do produto: "))
desc = float(input("Digite a porcentagem do desconto(em decimal): "))
comissao = float(input("Digite a porentagem do valor da comissão(em decimal): "))
print("O valor original do produto é: ", valor)
print("O desconto é de: ", desc)
valor = calculo(valor, desc)
print("O valor final do produto é de: ", valor)
comissao = comissiones(valor, comissao)
print("O valor da comissão é de: ", comissao)




