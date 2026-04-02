"""
14. Faça um algoritmo que apresente, para um salário informado pelo 
usuário, um novo salário com aumento de 37%.
"""
salario = float(input("Por favor, informe o valor do salário: "))
novo_salario = salario + (salario * 0.37)
print(f"O novo salário é: {novo_salario:.2f}")