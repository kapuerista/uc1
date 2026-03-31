import math
a = float(input("Digite o valor de a: "))
b = float(input("Digite o valor de b: "))
c = float(input("Digite o valor de c: "))

delta = b**2 - 4*a*c
x = -b / (2*a)

if delta < 0:
    print("Não existem raízes reais")

elif delta == 0:
    print("As raízes são iguais.")
    print("x =", x)

else:
    x1 = float(-b + math.sqrt(delta)) / (2*a)
    x2 = float(-b - math.sqrt(delta)) / (2*a)
    print("x1= ",x1)
    print("x2 = ", x2)