# Cria uma função que recebe uma temperatura em Celsius
def converterCelsius(tempInicial: float):

    # Aplica a fórmula de conversão de Celsius para Fahrenheit
    # Fahrenheit = (Celsius * 1.8) + 32
    tempFahrenheit = ((tempInicial * 1.8) + 32)

    # Retorna o resultado da conversão
    return tempFahrenheit


# Solicita ao usuário uma temperatura e converte o valor para float
tempInicial = float(input("Insira a temperatura inicial: "))

# Chama a função, enviando a temperatura digitada como argumento
tempCovertida = converterCelsius(tempInicial)

# Exibe o resultado da conversão
print(f"A temperatura atual é: {tempCovertida}")