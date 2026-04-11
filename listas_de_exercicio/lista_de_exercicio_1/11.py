"""
11. Faça um algoritmo que receba o preço de custo de um produto e mostre 
o valor de venda. O valor de venda do produto corresponde ao preço de custo 
mais um acréscimo de acordo com um percentual informado pelo usuário.
A expressão matemática para somar uma porcentagem a um valor é:
"""
preco_de_custo = float(input("Informe o valor de custo: "))
acrescimo = float(input("Informe o percentual desejado: "))
valor_de_venda = preco_de_custo * (1 + acrescimo /100)
print(f"O valor final do produto é: {valor_de_venda:.2f}")