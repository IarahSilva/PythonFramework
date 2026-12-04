# Função responsável por comparar dois números
def maior_numero(num1, num2):

    # Verifica se o primeiro número é maior que o segundo
    if num1 > num2:
        return f"O número maior é o {num1}!"

    # Verifica se o segundo número é maior que o primeiro
    elif num2 > num1:
        return f"O número maior é o {num2}!"

    # Verifica se os dois números possuem o mesmo valor
    elif num1 == num2:
        return "Os números são iguais!"

    # Retorna uma mensagem caso nenhuma condição seja atendida
    else:
        return "Número não identificado!"


# Solicita o primeiro número e converte para float
num1 = float(input("Insira o primeiro número: "))

# Solicita o segundo número e converte para float
num2 = float(input("Insira o segundo número: "))

# Chama a função e armazena o resultado
resultado = maior_numero(num1, num2)

# Exibe o resultado retornado pela função
print(resultado)