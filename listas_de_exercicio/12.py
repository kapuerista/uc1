"""
12. O custo ao consumidor de um carro novo é a soma do custo de fábrica 
com a percentagem do distribuidor e dos impostos (aplicados, primeiro os 
impostos sobre o custo de fábrica e depois a percentagem do distribuidor sobre 
o resultado). Supondo que a percentagem do distribuidor seja de 28% e os 
impostos 45%. Escrever um algoritmo que leia o custo de fábrica de um carro e 
informe o custo ao consumidor do mesmo
"""
valor_carro = float(input("Informe o valor de fábrica do veículo: "))
impostos = 0.45
porcentagem_distribuidor = 0.28# Primeiro: aplica impostos
valor_com_impostos = valor_carro * (1 + impostos)

# Depois: aplica distribuidor
custo_consumidor = valor_com_impostos * (1 + porcentagem_distribuidor)

print(f"Custo ao consumidor: {custo_consumidor:.2f}")