aplicacao_mensal = float(input("Informe a aplicação mensal: "))
taxa = float(input("Informe a taxa mensal(em %):  ")) / 100
meses = int(input("Informe número de meses:  "))
valor_acumulado = float(aplicacao_mensal*((1+taxa)**meses-1)) / taxa
print(f"O valor acumulado após {meses} meses: R${valor_acumulado:.2f}")