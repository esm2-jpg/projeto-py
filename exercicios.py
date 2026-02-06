nome = input("Digite seu nome: ")


while True:
    idade = int(input("Digite sua idade: "))

    if idade >= 18:
        print(f"{nome} é maior de idade, pois tem {idade} de idade")

    elif 12 <= idade <= 17:
        print(f"{nome} é adolescente, pois tem {idade} de idade")

    elif idade >= 60:
        print(f"{nome} é idoso, pois tem {idade} de idade")

    else:
        print(f"{nome} é menor de idade, pois tem {idade} de idade")


    saida = input(f"O senhor {nome} gostaria de continuar? (sim/não)").lower()

    if saida == "não":
        print(f"o senhor {nome} encerrou o programa")       
        break



