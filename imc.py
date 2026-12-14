# Projeto acadêmico - Cálculo de IMC em Python (Google Cloud Shell)

def calcular_imc(peso, altura):
    return peso / (altura ** 2)

def classificar(imc):
    if imc < 18.5:
        return "Abaixo do peso"
    elif imc < 25:
        return "Peso normal"
    elif imc < 30:
        return "Sobrepeso"
    else:
        return "Obesidade"

peso = float(input("Informe seu peso (kg): "))
altura = float(input("Informe sua altura (m): "))

imc = calcular_imc(peso, altura)
print(f"Seu IMC é {imc:.2f} - {classificar(imc)}")
