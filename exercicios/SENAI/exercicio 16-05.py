
# Define uma função chamada saudacao
# Recebe dois parâmetros do tipo string (texto)
def saudacao(cidade: str, nome: str):

    # Exibe uma mensagem de boas-vindas utilizando os parâmetros recebidos
    print(f"Olá {nome}, Seja Bem-Vindo a cidade de {cidade}!")

    # Retorna uma mensagem para quem chamou a função
    return "Aproveite sua Viagem!"


# Solicita ao usuário que informe seu nome
nome = input("Insira seu nome: ")

# Solicita ao usuário que informe o nome da cidade
cidade = input("Insira o nome de sua cidade: ")

# Chama a função passando os argumentos pelo nome
# Armazena o valor retornado na variável saudacaoPronta
saudacaoPronta = saudacao(cidade=cidade, nome=nome)

# Exibe a mensagem retornada pela função
print(saudacaoPronta)
