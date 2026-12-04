# Função responsável por calcular a média de duas notas
def calcular_media(n1, n2):

    # Soma as duas notas e divide o resultado por 2
    media = (n1 + n2) / 2

    # Exibe a média calculada
    print(f"Sua média foi: {media}")

    # Retorna o resultado para que possa ser utilizado posteriormente
    return media


# Solicita a primeira nota e converte para float
n1 = float(input("Insira sua primeira nota: "))

# Solicita a segunda nota e converte para float
n2 = float(input("Insira sua segunda nota: "))

# Chama a função e envia as duas notas como argumentos
calcular_media(n1, n2)