# Importa a função sleep e cria um apelido chamado temp
from time import sleep as temp

# Importa a função system e cria um apelido chamado limptela
from os import system as limptela

# Limpa o terminal (cls funciona no Windows)
limptela('cls')


# Função responsável por exibir o menu e receber os dados do usuário
def menu(user, age):

    # Exibe uma mensagem personalizada com nome e idade
    print(f"Bem-Vindo {user} ao SENAI!\nVocê possui {age} anos!\nSelecione uma opção abaixo: ")

    # Apresenta as opções disponíveis
    print("1- Recepção\n2- Secretária\n3- Sala de aula\n4- Diretoria\n5- Sair")

    # Recebe a opção escolhida pelo usuário
    opcao = input("-> ")

    # Retorna a opção para ser utilizada em outra parte do programa
    return opcao


# Função responsável por verificar a opção selecionada
def escolha(sel):

    # Match compara o valor recebido com diferentes possibilidades
    match sel:

        # Caso o usuário escolha 1
        case "1":
            print("Você pode ir para a recepção!")

        # Caso o usuário escolha 2
        case "2":
            print("Você pode ir para a secretaria!")

        # Caso o usuário escolha 3
        case "3":
            print("Você pode ir para a sala de aula!")

        # Caso o usuário escolha 4
        case "4":
            print("Você pode ir para a diretoria!")

        # Caso o usuário escolha 5
        case "5":
            print("Você escolheu sair!")

        # Caso nenhuma opção anterior seja selecionada
        case _:
            print("Opção inválida!")


# Cria um laço de repetição infinito
while True:

    # Solicita o nome do usuário
    nome = input("Insira seu nome: ")

    # Solicita a idade e converte para inteiro
    idade = int(input("Informe a sua idade: "))

    # Chama a função menu e recebe a opção escolhida
    op = menu(nome, idade)

    # Envia a opção para a função escolha
    escolha(op)