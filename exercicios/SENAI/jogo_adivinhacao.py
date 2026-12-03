
import random  # Importa a biblioteca responsável por gerar números aleatórios


# Gera um número aleatório entre 1 e 100
# randint() inclui os dois limites: 1 e 100
numero = random.randint(1, 100)


# Inicializa o contador de tentativas
tentativas = 0


# Exibe o cabeçalho do jogo
print("================================")
print("       JOGO DE ADIVINHAÇÃO")
print("================================")

# Informa ao jogador o intervalo do número secreto
print("\nPensei em um número de 1 a 100!\n")


# Continua repetindo enquanto o jogador não acertar
while True:

    # Solicita um palpite e converte a resposta para inteiro
    tentativa = int(input("Digite seu palpite: "))

    # Adiciona uma tentativa ao contador
    tentativas += 1

    # Verifica se o jogador acertou o número secreto
    if tentativa == numero:

        print("\nPARABÉNS! Você acertou!")

        # Exibe a quantidade de tentativas utilizadas
        print("Tentativas:", tentativas)

        # Encerra o laço de repetição
        break

    # Verifica se o número secreto é maior que o palpite
    elif tentativa < numero:

        print("O número é maior!\n")

    # Caso não seja igual nem menor, o número secreto é menor
    else:

        print("O número é menor!\n")
