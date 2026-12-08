print("Programa para listar numeros")
print()

l=[]

for i in range(12):
    v=int(input(f"Insira o {i+1} valor:"))
    l.append(v)

l.sort()

l.pop(0)
l.pop(10)


print(l)