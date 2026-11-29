
# Define uma função geradora chamada geral_ids
# Recebe um parâmetro chamado limite do tipo inteiro
def geral_ids(limite: int):

    # Inicializa o contador começando pelo número 1
    contador = 1

    # Repete enquanto o contador for menor ou igual ao limite
    while contador <= limite:

        # Retorna temporariamente o valor atual do contador
        # O yield pausa a função e guarda seu estado
        yield contador

        # Incrementa o contador em 1
        contador = contador + 1


# Percorre os valores gerados pela função geral_ids
# O número 3 define o limite de IDs que serão gerados
for numero in geral_ids(3):

    # Exibe cada ID gerado
    print(f"ID Gerado: {numero}")
