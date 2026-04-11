"""
10. A Loja “Compre aqui” está vendendo seus produtos em 05 (cinco) 
prestações sem juros. Faça um algoritmo que receba um valor de uma compra 
e mostre o valor das prestações
"""
preco_produto = float(input("Informe o valor do produto: "))
preco_final = preco_produto / 5
print(f"O valor da compra é : {preco_produto: .2f} e o valor da prestação é: {preco_final: .2f}")