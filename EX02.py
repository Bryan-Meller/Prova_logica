print("Programa para calcular vaolor final de venda")
print()

v = float(input("insira o valor da compra: "))

while True:
    print("metodos disponiveis: a vista ou parcelado")
    m = input("defina o metodo de pagamento: ").lower()
    if m == "a vista":
        vista = input("Dinheiro, pix ou cartão? ").lower()
        if vista == "dinheiro" or vista == "pix":
            v = v-v*10/100
            break
        if vista == "cartão":
            v = v-v*5/100
            break

    elif m == "parcelado":
        parcelado = input("em 3 vezes ou mais? ").lower()
        if parcelado == "em 3 vezes":
            break
        if parcelado == "mais":
            v = v+v*15/100
            break

    else:
        print("metodo invalido, tente novamente")

print(f"O valor final da compra é: {v:.2f}R$")