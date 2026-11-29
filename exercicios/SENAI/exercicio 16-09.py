
# Define uma função chamada soma_protegida
# Recebe dois parâmetros inteiros: num1 e num2
# -> int indica que o retorno esperado seria um número inteiro
def soma_protegida(num1: int, num2: int) -> int:

    # Verifica se num1 é verdadeiro (diferente de zero)
    # E se num2 é maior ou igual a zero
    if (num1 and num2 >= 0):

        # Realiza a soma dos dois números
        soma = num1 + num2

        # Exibe o resultado da soma
        return print(f"A soma final foi: {soma}")

    # Verifica se num1 é verdadeiro (diferente de zero)
    # E se num2 é menor que zero
    elif (num1 and num2 < 0):

        # Exibe uma mensagem de número inválido
        return print("Número inválido!")


# Solicita ao usuário o primeiro número inteiro
num1 = int(input("Insira o primeiro número: "))

# Solicita ao usuário o segundo número inteiro
num2 = int(input("Insira o segundo número: "))
