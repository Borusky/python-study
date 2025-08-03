# Exercicio Area de um circulo
# Formula - A = π * r²
import math

raio = float(input("Insira o raio do circulo: "))
A = math.pi * pow(raio, 2)
print(f"O valor da area eh {round(A, 2)} cm")