
# Define uma função chamada Lambda que recebe um número
def Lambda(num):

    # Multiplica o número recebido por 5
    mult = num * 5

    # Retorna o resultado da multiplicação
    return mult


# Solicita ao usuário um número
# float() permite receber números inteiros ou decimais
num = float(input("Insira o número que será multiplicado: "))

# Chama a função Lambda passando o número informado
# Armazena o valor retornado na variável resultado
resultado = Lambda(num)

# Exibe o resultado da multiplicação
print(f"O valor resultante é: {resultado}")
