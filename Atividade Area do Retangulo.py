# Exercicio Area do Retangulo

base = float(input("Qual a base do retangulo? "))
altura = float(input("Qual a altura do retangulo? "))
area = base * altura

if base == altura:
    print(f"A area eh: {area}, mas isso eh um quadrado!!")
else:
    print(f"A area do retangulo: {area}cm²")
