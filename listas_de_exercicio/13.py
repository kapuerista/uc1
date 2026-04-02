"""
13. Elabore um algoritmo que leia o tamanho do lado de um quadrado e 
informe a área e o perímetro do quadrado, onde:
 Perímetro = 4 * L
 Área = L ^ 2.
"""
lado_quadrado = float(input("Informe o tamanho do lado do quadrado: "))
perimetro = 4 * lado_quadrado
area = lado_quadrado ** 2
print(f"O perímetro é: {perimetro:.2f}")
print(f"A área do quadrado é: {area:.2f}")