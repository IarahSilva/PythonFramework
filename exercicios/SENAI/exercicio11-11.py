# Função responsável por calcular o IMC
def calcula_imc(alt, peso):

    # Fórmula do IMC: peso dividido pela altura ao quadrado
    imc = peso / (alt ** 2)

    # Retorna o resultado do cálculo
    return imc


# Função responsável por classificar o resultado do IMC
def classificacao(resultado):

    # Verifica se o IMC está abaixo de 18.5
    if resultado < 18.5:
        return "Abaixo do peso!"

    # Verifica se o IMC está entre 18.5 e 24.9
    elif resultado < 25:
        return "Peso normal!"

    # Verifica se o IMC está entre 25 e 29.9
    elif resultado < 30:
        return "Sobrepeso!"

    # Se não entrou nas condições anteriores, o IMC é igual ou superior a 30
    else:
        return "Obesidade!"


# Solicita a altura em metros
alt = float(input("Informe sua altura em metros: "))

# Solicita o peso em quilogramas
peso = float(input("Informe seu peso em kg: "))

# Chama a função de cálculo e armazena o resultado
resultado = calcula_imc(alt, peso)

# Exibe o IMC com duas casas decimais
print(f"Possui um IMC de: {resultado:.2f}")

# Envia o resultado do IMC para a função de classificação
clas = classificacao(resultado)

# Exibe a classificação retornada pela função
print(f"Sua classificação: {clas}")