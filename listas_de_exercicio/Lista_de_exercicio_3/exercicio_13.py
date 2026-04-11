"""
3. Um concurso vestibular apresentou três provas: Português, Matemática 
e Conhecimentos Gerais. Considerando que N candidatos participaram do 
concurso, escreva um algoritmo que forneça:
a) Nome dos candidatos aprovados;
b) Média da prova de português;
c) O número de candidatos que obtiveram média maior que 4.5 e nota na 
prova de Conhecimentos Geral maior que 6,0;
d) O número de candidatos aprovados que obtiveram nota em Matemática 
acima de 5,0.
 Obs.: Considere que é aprovado no concurso o candidato que tiver média 
acima de 4.0 e nenhuma nota abaixo de 2.0.
"""
class Aluno:
    def __init__(self, nome, notaPortugues, notaMatematica, notaGerais):
        self.nome = nome
        self.notaPortugues = notaPortugues
        self.notaMatematica = notaMatematica
        self.notaGerais = notaGerais
        self.media = 0

    def calcular_media(self):
        self.media = (self.notaPortugues + self.notaMatematica + self.notaGerais) / 3


# Inicializações
qtd_alunos = 0
soma_portugues = 0
media_maior_4_5_cg_maior_6 = 0
aprovados_matematica_maior_5 = 0
alunos_aprovados = []

tem_mais_alunos = "sim"

while tem_mais_alunos.lower() == "sim":
    qtd_alunos += 1

    nome = input(f"Informe o nome do {qtd_alunos}º aluno: ")
    notaP = float(input("Nota de Português: "))
    notaM = float(input("Nota de Matemática: "))
    notaG = float(input("Nota de Conhecimentos Gerais: "))

    aluno = Aluno(nome, notaP, notaM, notaG)
    aluno.calcular_media()

    # Soma para média de português
    soma_portugues += aluno.notaPortugues

    # Verifica aprovação (exemplo: média >= 4 e notas > 2)
    if aluno.media >= 4 and aluno.notaPortugues > 2 and aluno.notaMatematica > 2 and aluno.notaGerais > 2:
        alunos_aprovados.append(aluno.nome)

        if aluno.notaMatematica > 5:
            aprovados_matematica_maior_5 += 1

    # Condição da letra (c)
    if aluno.media > 4.5 and aluno.notaGerais > 6:
        media_maior_4_5_cg_maior_6 += 1

    tem_mais_alunos = input("Deseja adicionar outro aluno? (sim/não): ")

# Resultados
print("\n--- RESULTADOS ---")

# a)
print("Aprovados:", alunos_aprovados)

# b)
if qtd_alunos > 0:
    media_portugues = soma_portugues / qtd_alunos
    print("Média de Português:", media_portugues)

# c)
print("Qtd com média > 4.5 e CG > 6:", media_maior_4_5_cg_maior_6)

# d)
print("Aprovados com Matemática > 5:", aprovados_matematica_maior_5)
