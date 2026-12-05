# Solicita ao usuário que digite uma frase
frase_digitada = input("Insira uma frase: ")

# Inicializa as variáveis contadoras
contador_letras = 0
soma = 0

# Armazena todas as consoantes, em letras minúsculas e maiúsculas
consoantes = "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ"

# Percorre cada caractere da frase digitada
for letra in frase_digitada:

    # Verifica se o caractere atual está dentro da lista de consoantes
    if letra in consoantes:

        # Incrementa o contador em 1 quando encontra uma consoante
        soma = contador_letras =+ 1

        # Exibe a quantidade encontrada até o momento
        print(soma)