def indentifica_ddd():
    d = {}
    arquivo = open("ddd_estado.csv", mode="r", encoding="utf8")
    try:
        for linha in arquivo:
            partes = linha.split(",")
            if len(partes) == 2:
                ddd = partes[0]
                nome = partes[1]
                d[ddd] = (nome,)
    finally:
        arquivo.close()

    return d



print("Programa para identificar região de um DDD")
print()

d = indentifica_ddd()


ddd = input("Informe o DDD: ")

if ddd in d:
    print(f"O estado deste DDD é: {d[ddd][0]}")

else:
    print("DDD incoreto!")

