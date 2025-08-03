# Exercicio Hipotenusa de um Triangulo
# Formula - C = √ a² + b²
import math

a = float(input("Insira a Medida: "))
b = float(input("Insira a Medida: "))
C = math.sqrt(pow(a, 2) + pow(b, 2))

print(f"O valor de C eh {round(C, 2)}")