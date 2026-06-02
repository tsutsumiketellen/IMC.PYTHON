
peso = float(input("Digite seu peso (kg): "))
altura = float(input("Digite sua altura (m): "))

imc = peso / (altura ** 2)



if imc < 18.5:
    print("Classificação: Magreza - 0")
elif imc < 25:
    print("Classificação: Normal - 0")
elif imc < 30:
    print("Classificação: Sobrepeso - I")
elif imc < 40:
    print("Classificação: Obesidade0 - II")
else:
    print("Classificação: Obesidade Grave - III")