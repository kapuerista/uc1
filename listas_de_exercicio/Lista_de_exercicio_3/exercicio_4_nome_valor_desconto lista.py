"""
Uma loja oferece para os seus clientes um determinado desconto de 
acordo com o valor da compra efetuada. O desconto é de 20%, se o valor da 
compra for maior ou igual a R$250,00 e 15%, se for menor. Construa um 
algoritmo que, para um grupo de dez clientes, mostre nome, valor da compra, 
desconto e valor a pagar de cada cliente. Determine também o quanto a loja 
arrecadou com esses clientes
"""
total_arrecadado = 0
for i in range(10):
    nome =  input("Nome: ")
    valor = float(input("Valor da compra: R$ "))
    print(f" Cliente {i+1}")
    
    if valor >= 250:
        desconto = valor * 0.20
    else:
        desconto = valor * 0.15

    valor_pagar = valor - desconto
    total_arrecadado += valor_pagar

    print("nome: ", nome)
    print("Valor da compra: R$", valor)
    print("Desconto: R$", desconto)
    print("Valor a pagar: R$", valor_pagar)

print("Total arrecadado pela loja: R$", total_arrecadado)
