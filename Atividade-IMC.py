
def calcular_imc(peso, altura):
 
    if peso <= 0:
        raise ValueError("Peso deve ser maior que zero.")
    if altura <= 0:
        raise ValueError("Altura deve ser maior que zero.")

    imc = peso / (altura ** 2)

    if imc < 18.5:
        classificacao = "Abaixo do peso"
    elif imc < 24.9:
        classificacao = "Peso normal"
    elif imc < 29.9:
        classificacao = "Sobrepeso"
    else:
        classificacao = "Obesidade"

    return imc, classificacao


def main():
    try:
        peso = float(input("Digite seu peso (kg): ").strip())
        altura = float(input("Digite sua altura (m): ").strip())
    except ValueError:
        print("Entrada inválida — use números (ex.: 70 ou 1.75).")
        return

    try:
        imc, status = calcular_imc(peso, altura)
    except ValueError as e:
        print("Erro:", e)
        return

    print(f"Seu IMC é {imc:.2f} - {status}")


if __name__ == "__main__":
    main()
