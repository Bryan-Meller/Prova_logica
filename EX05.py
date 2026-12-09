def medida_pessoa():
    d = []
    arquivo = open("hw_25000.csv", mode="r", encoding="utf8")
    try:
        for linha in arquivo:
            partes = linha.split(",")
            if len(partes) == 3:
                d.append(partes[1])
    finally:
        arquivo.close()

    return d



print("Programa para encontrar informações sobre alturas")
print()
d = medida_pessoa()
d.sort()
print(f"altura minima é: {d[0]}")

d.reverse()
print(f"altura maxima é: {d[0]}")
