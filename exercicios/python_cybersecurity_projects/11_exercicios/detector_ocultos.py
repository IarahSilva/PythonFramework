
import unicodedata  # Biblioteca para consultar informações dos caracteres Unicode
import os  # Biblioteca para verificar arquivos e caminhos


def analisar(caminho):  # Função que recebe o caminho do arquivo que será analisado

    # Verifica se o caminho informado corresponde a um arquivo existente
    if not os.path.isfile(caminho):
        print("Arquivo não encontrado.")  # Exibe mensagem caso o arquivo não exista
        return  # Encerra a função para evitar continuar a análise

    # Abre o arquivo em modo de leitura ("r"), utilizando a codificação UTF-8
    with open(caminho, "r", encoding="utf-8") as arquivo:

        texto = arquivo.read()  # Lê todo o conteúdo do arquivo e armazena em texto

    suspeitos = []  # Cria uma lista vazia para armazenar os caracteres suspeitos

    # Percorre cada caractere do texto, obtendo sua posição e seu conteúdo
    for posicao, caractere in enumerate(texto):

        # Identifica a categoria Unicode do caractere atual
        categoria = unicodedata.category(caractere)

        # Verifica se o caractere pertence a alguma das categorias investigadas:
        # Cf = caracteres de formatação
        # Cc = caracteres de controle
        # Cs = unidades substitutas Unicode (surrogates)
        if categoria in ("Cf", "Cc", "Cs"):

            # Adiciona uma tupla à lista com:
            # posição do caractere, código numérico Unicode e categoria
            suspeitos.append(
                (posicao, ord(caractere), categoria)
            )

    # Exibe o título do relatório
    print("\nANÁLISE DE CARACTERES")

    # Conta e apresenta a quantidade total de caracteres do texto
    print("Total de caracteres:", len(texto))

    # Conta e apresenta quantos caracteres suspeitos foram encontrados
    print("Caracteres suspeitos:", len(suspeitos))

    # Percorre a lista de suspeitos, separando os dados de cada tupla
    for posicao, codigo, categoria in suspeitos:

        # Converte o código numérico novamente em caractere
        # Depois, obtém o nome oficial do caractere Unicode
        # "SEM NOME" é utilizado caso não exista um nome definido
        nome = unicodedata.name(
            chr(codigo), "SEM NOME"
        )

        # Exibe os dados do caractere suspeito
        print(
            f"Posição: {posicao} | "  # Mostra onde o caractere está no texto
            f"Unicode: U+{codigo:04X} | "  # Exibe o código em hexadecimal
            f"Categoria: {categoria} | "  # Mostra a categoria Unicode
            f"Nome: {nome}"  # Apresenta o nome do caractere
        )


# Verifica se este arquivo Python está sendo executado diretamente
if __name__ == "__main__":

    # Solicita ao usuário o caminho ou nome do arquivo que será analisado
    caminho = input("Arquivo de texto: ")

    # Chama a função e envia o caminho informado pelo usuário
    analisar(caminho)


# EXEMPLO DE SAÍDA NO TERMINAL:
#
# ANÁLISE DE CARACTERES
#
# Total de caracteres: 35
# Caracteres suspeitos: 1
#
# Posição: 12
# Unicode: U+200B
# Categoria: Cf
# Nome: ZERO WIDTH SPACE
