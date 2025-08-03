# Exercicio Lista de Compras

item = input("O que gostaria de comprar? ")
valor = float(input(f"Qual o valor do {item}? "))
quantidade = int(input(f"Qual a quantidade do {item}? "))
total = valor * quantidade

if quantidade == 1:
    print(f"Voce ira pagar R${total:.2f} por 1 {item} ")
else:
    print(f"Voce ira pagar R${total:.2f} por {quantidade} {item}s ")