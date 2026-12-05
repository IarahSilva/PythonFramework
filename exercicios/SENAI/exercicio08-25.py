# Inicializa o contador de ocorrências da letra
contador_letra = 0

# Solicita ao usuário que digite uma frase
frase = input("Insira uma frase: ")

# Solicita ao usuário que digite a letra que deseja procurar
letra = input("Insira uma letra: ")

# Percorre cada caractere da frase
for i in frase:

    # Verifica se o caractere atual corresponde à letra informada
    if i in letra:

        # Incrementa o contador em 1 a cada ocorrência encontrada
        contador_letra += 1

# Exibe a quantidade de ocorrências encontradas
print(f"\nA frase '{frase}' tem {contador_letra} letras presentes!")