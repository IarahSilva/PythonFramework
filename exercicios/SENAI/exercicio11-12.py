# Cria uma função que recebe uma frase como parâmetro
def contar_vogais(frase):

    # Armazena todas as vogais, maiúsculas e minúsculas
    vogais = "aeiouAEIOU"

    # Inicializa o contador em zero
    contador = 0

    # Percorre cada letra da frase
    for letra in frase:

        # Verifica se a letra atual está dentro da variável vogais
        if letra in vogais:

            # Se for uma vogal, acrescenta 1 ao contador
            contador += 1

    # Retorna a quantidade total de vogais encontradas
    return contador


# Define a frase que será analisada
frase = "Ola Mundo!"

# Chama a função e armazena o resultado
total_vogais = contar_vogais(frase)

# Exibe a quantidade de vogais encontradas
print(f"A frase atual contém {total_vogais} vogais!")