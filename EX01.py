print("Programa para calcular o triplo do quadrado de um número então subtrair por 3")
print()

def calcular_valor(x):
    return 3*x**2-3

x = float(input("insira o valor a ser calculado: "))

print(f"O resultado é: {calcular_valor(x):.4f}")