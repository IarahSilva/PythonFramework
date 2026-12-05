# Solicita ao usuário que digite uma frase
frase_antiga = input("Insira uma frase: ")

# Inicializa uma variável que armazenará a nova frase
nova_frase = " "

# Armazena todas as vogais, em letras minúsculas e maiúsculas
vogais = "aeiouAEIOU"

# Percorre cada caractere da frase digitada
for i in frase_antiga:

    # Verifica se o caractere NÃO está dentro da variável vogais
    if i not in vogais:

        # Adiciona o caractere à nova frase
        nova_frase = nova_frase + i

        # Exibe a nova frase a cada repetição
        print(nova_frase)