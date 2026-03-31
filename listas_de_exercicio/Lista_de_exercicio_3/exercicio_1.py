"""
1. Dado o conjunto de instruções a seguir, coloque o comando de repetição 
adequadamente, de forma a:
a) Executar o conjunto dez vezes;
b) Executar zero vezes;
c) Executar o conjunto cem vezes utilizando duas estruturas de repetição;
d) Executar N vezes, onde N é uma variável informada pelo usuário.
leia A 
leia B
Modulo <- A - B
escreva Modulo
"""
for i in range(10):
    A = float(input("Digite A: "))
    B = float(input("Digite B: "))
    modulo = A - B
    print("Modulo:", modulo)
