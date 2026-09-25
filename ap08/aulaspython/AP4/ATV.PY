cod = int(input("Digite o código: "))
dez = 1
while cod < 0:
    cod = float(input("Digite novamente um valor positivo: "))
while cod // dez > 0: 
    dez = dez * 10
    algorismo = cod // dez
    algorismo = algorismo % (dez/10)
    print(algorismo)
    

bar = cod //10
alg =  cod % 10
