import math
cateto_1 = float(input("informe o primeiro cateto: "))
cateto_2 = float(input("informe o segundo cateto: "))
x = (cateto_1**2)
y = (cateto_2**2)
hipotenusa = math.sqrt (cateto_1 + cateto_2) 
print(f"A hipotenusa é : {hipotenusa: .2f}")
