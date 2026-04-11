import math
distancia = float(input("Qual a distância do trajeto em Km? "))
velocidade = float(input("Quantos km/h o veículo está? "))
tempo = float(distancia / velocidade)
velocidade_ms = velocidade / 3,6
print(f"Você levará {tempo: .2f} horas para chegar no local.")
print(f"Você está {velocidade_ms} metros por segundo.")