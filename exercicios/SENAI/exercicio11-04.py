# Importa a biblioteca random, responsável por gerar valores aleatórios
import random


# Cria uma função para simular o lançamento de um dado
def rolar_dado():

    # Gera um número inteiro aleatório entre 1 e 6
    numero_aleatorio = random.randint(1, 6)

    # Exibe o número sorteado
    print(f"Número do dado tirado -> {numero_aleatorio}")


# Chama a função para realizar o lançamento
rolar_dado()