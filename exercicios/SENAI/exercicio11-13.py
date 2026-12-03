# Função responsável por calcular o desconto
def aplicar_desconto(preco: float, perc: float):

    # Calcula o valor do desconto com base no preço
    desconto = (perc / 100) * preco

    # Subtrai o desconto do preço original e retorna o resultado
    return preco - desconto


# Solicita o preço original e converte para número decimal
preco = float(input("Insira o valor do preço: "))

# Solicita o percentual de desconto
perc = float(input("Informe qual foi o percentual de desconto (%): "))

# Chama a função, passando o preço e o percentual
preco_final = aplicar_desconto(preco, perc)

# Exibe o preço final com duas casas decimais
print(f"O preço final com o desconto foi de: R$ {preco_final:.2f}")