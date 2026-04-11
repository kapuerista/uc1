""""
. Ler uma temperatura em graus Celsius e apresentá-la convertida para 
graus Fahrenheit. A fórmula de conversão é:
 F=(9*C+160) / 5 onde
o F é a temperatura em Fahrenheit.
o C é a temperatura em Celsius.
"""
temperatura_celsius = float(input("Informe a temperatura em graus Celsius: "))
temperatura_fahrenheit = float(9* temperatura_celsius + 160) / 5
print(f"A temperatura em Fahrenheit é :{temperatura_fahrenheit: .2f} ")
