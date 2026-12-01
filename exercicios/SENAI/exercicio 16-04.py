
# Define uma função chamada AreaQuadrada
# O * obriga que o parâmetro num seja passado pelo nome
# num: float indica que o parâmetro deve ser um número decimal
# -> float indica que a função retorna um número decimal
def AreaQuadrada(*, num: float) -> float:

    # Calcula a área do quadrado elevando o lado ao quadrado
    areaFinal = (num ** 2)

    # Retorna o valor calculado
    return areaFinal


# Solicita ao usuário o tamanho do lado do quadrado
# float() converte o valor digitado para número decimal
num = float(input("Insira o tamanho do lado do quadrado: "))

# Chama a função passando o argumento pelo nome
# Armazena o resultado na variável AreaCalculada
AreaCalculada = AreaQuadrada(num=num)

# Exibe o resultado da área calculada
print(f"A área é igual a: {AreaCalculada}")
