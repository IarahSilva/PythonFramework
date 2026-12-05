# Solicita ao usuário que digite uma palavra
palavra = input("Insira uma palavra: ")

# Inicializa uma variável que armazenará a palavra invertida
palavra_invertida = " "

# Percorre cada letra da palavra digitada
for letra in palavra:

    # Adiciona a letra atual antes do conteúdo já armazenado
    palavra_invertida = letra + palavra

    # Exibe o resultado a cada repetição
    print(palavra_invertida)