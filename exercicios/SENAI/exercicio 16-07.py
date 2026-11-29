
# Define uma função chamada contadorLetras
# palavra: str indica que o parâmetro recebe um texto
# -> int indica que a função retorna um número inteiro
def contadorLetras(palavra: str) -> int:

    # Conta a quantidade de caracteres existentes na palavra
    quant = len(palavra)

    # Armazena a quantidade encontrada na variável res
    res = quant

    # Retorna a quantidade total de caracteres
    return res


# Solicita ao usuário que digite uma palavra
palavra = input("Insira a palavra: ")

# Chama a função passando a palavra como argumento
# Armazena o resultado retornado na variável QuantTotalLetras
QuantTotalLetras = contadorLetras(palavra)

# Exibe a quantidade total de letras
print(f"A quantidade de letras é: {QuantTotalLetras}")
