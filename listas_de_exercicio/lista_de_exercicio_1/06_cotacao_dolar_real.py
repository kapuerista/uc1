dolares = float(input("How many dollares do you have? "))
cotacao = float(input("What is the dollar exchange rate? "))
reais = float(dolares * cotacao)
print(f"You have R$ {reais: .2f}")
