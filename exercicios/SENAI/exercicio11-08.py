# Função responsável por verificar se um número é par ou ímpar
def e_par(numero):

    # Verifica se o resto da divisão do número por 2 é igual a zero
    if numero % 2 == 0:

        # Retorna uma mensagem informando que o número é par
        return f"O número {numero} é par!"

    # Caso contrário, o número é ímpar
    else:

        # Retorna uma mensagem informando que o número é ímpar
        return f"O número {numero} é ímpar!"


# Solicita um número inteiro ao usuário
numero = int(input("Insira um número: "))

# Chama a função e armazena a mensagem retornada
resultado = e_par(numero)

# Exibe o resultado na tela
print(resultado)
