# Importa a biblioteca math, que possui funções matemáticas
import math


# Cria uma função para calcular a potência
def calcular_potencia():

    # Utiliza math.pow() para elevar 2 à potência de 10
    # O primeiro argumento é a base e o segundo é o expoente
    num_elevado = math.pow(2, 10)

    # Exibe o resultado na tela
    print(f"Dois elevado a 10 = {num_elevado}")


# Chama a função para executar o cálculo
calcular_potencia()