"""
Elabore um algoritmo que imprima todos os números pares 
compreendidos entre 85 e 907. O algoritmo deve também calcular e mostrar a 
soma desses valores
"""
lista = list(range(85, 97))
par = [ ]
total = 0
for numero in range(85, 97):
    if numero % 2 == 0:
        par.append (numero)
        total += numero
print("Lista de números pares:", par)
print("A soma dos números pares:", total)