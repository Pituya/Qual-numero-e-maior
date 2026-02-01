while True:
    Num1 = int(input("Escreva um valor:"))
    Num2 = int(input("Escreva outro valor:"))

    if Num1 > Num2:
        print(f"O maior valor é: {Num1}")

        Continuar = input("Deseja sontinuar[S/N]")
        if Continuar == "N" or "n":
            break
        else:
            True
    elif Num1 < Num2:
        print(f"O maior valor é: {Num2}")
        Continuar = input("Deseja sontinuar[S/N]")
        if Continuar == "N" or "n":
            break
        else:
            True
    else:
        print("São iguais, por favor escreva outro número")