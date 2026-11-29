
# Define a função de divisão
def divisaoNumeros(num1: int, num2: int) -> float:

    # Verifica se o divisor é diferente de zero
    if num2 != 0:

        # Realiza a divisão
        div = num1 / num2

        # Retorna o resultado
        return div

    else:
        # Informa que a divisão por zero não é permitida
        print("A divisão não pode ser feita por 0!")
        return None


# Recebe os dois números inteiros
num1 = int(input("Insira o primeiro número: "))
num2 = int(input("Insira o segundo número: "))

# Chama a função e armazena o resultado
resultado = divisaoNumeros(num1, num2)

# Exibe o resultado somente se a divisão foi realizada
if resultado is not None:
    print(f"A divisão final foi de: {resultado}")
