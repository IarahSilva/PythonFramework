
# Define uma função chamada verificacao
# O * obriga que o argumento seja passado pelo nome
# num: int indica que o parâmetro recebe um número inteiro
# -> int indica o tipo de retorno declarado
def verificacao(*, num: int) -> int:

    # Verifica se o resto da divisão do número por 2 é igual a zero
    if (num % 2 == 0):

        # Se o resto for zero, retorna True (número par)
        return True

    else:
        # Se o resto for diferente de zero, retorna False (número ímpar)
        return False


# Solicita ao usuário um número inteiro
num = int(input("Insira um número inteiro: "))

# Chama a função passando o argumento pelo nome
# Armazena o resultado retornado na variável resulVerificacao
resulVerificacao = verificacao(num=num)

# Exibe o resultado da verificação
print(f"O número digitado é: {resulVerificacao}")
