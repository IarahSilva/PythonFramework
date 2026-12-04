# Cria uma função chamada apresentação que recebe dois parâmetros
def apresentação(user, age):

    # Utiliza f-string para inserir as variáveis dentro da mensagem
    print(f"Olá, meu nome é {user}! E tenho {age} anos.")


# Solicita o nome do usuário
nome = input("Insira seu nome: ")

# Solicita a idade e converte o valor para inteiro
idade = int(input("Informe a sua idade: "))

# Chama a função, passando nome e idade como argumentos
apresentação(nome, idade)