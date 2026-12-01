
# Importa Fernet, responsável pela criptografia e descriptografia.
from cryptography.fernet import Fernet

# Importa os recursos para verificar a existência de arquivos.
import os

# Define o nome do arquivo que armazenará a chave de criptografia.
CHAVE = "chave.key"


# Função responsável por obter ou gerar a chave.
def obter_chave():

    # Verifica se o arquivo da chave ainda não existe.
    if not os.path.exists(CHAVE):

        # Gera uma nova chave de criptografia.
        chave = Fernet.generate_key()

        # Abre o arquivo para escrita em modo binário.
        with open(CHAVE, "wb") as f:

            # Grava a chave dentro do arquivo.
            f.write(chave)

    # Abre o arquivo da chave em modo de leitura binária.
    with open(CHAVE, "rb") as f:

        # Lê a chave e cria um objeto Fernet.
        # Esse objeto será utilizado para criptografar e descriptografar.
        return Fernet(f.read())


# Função responsável por criptografar um arquivo.
def criptografar(caminho, fernet):

    # Abre o arquivo original em modo de leitura binária.
    with open(caminho, "rb") as f:

        # Lê todo o conteúdo do arquivo.
        dados = f.read()

    # Criptografa os dados utilizando a chave Fernet.
    resultado = fernet.encrypt(dados)

    # Cria um novo arquivo com a extensão .enc.
    with open(caminho + ".enc", "wb") as f:

        # Grava o conteúdo criptografado no novo arquivo.
        f.write(resultado)

    # Informa que a criptografia foi concluída.
    print("Arquivo criptografado!")


# Função responsável por descriptografar um arquivo.
def descriptografar(caminho, fernet):

    # Abre o arquivo criptografado em modo de leitura binária.
    with open(caminho, "rb") as f:

        # Lê os dados criptografados.
        dados = f.read()

    # Descriptografa os dados utilizando a mesma chave.
    resultado = fernet.decrypt(dados)

    # Remove a extensão .enc e adiciona .dec ao nome.
    destino = caminho.removesuffix(".enc") + ".dec"

    # Cria um novo arquivo para armazenar os dados recuperados.
    with open(destino, "wb") as f:

        # Grava o conteúdo original recuperado.
        f.write(resultado)

    # Exibe o nome do arquivo recuperado.
    print("Arquivo recuperado:", destino)


# Verifica se o arquivo está sendo executado diretamente.
if __name__ == "__main__":

    # Obtém a chave existente ou gera uma nova.
    fernet = obter_chave()

    # Apresenta as opções disponíveis.
    print("1 - Criptografar")
    print("2 - Descriptografar")

    # Recebe a opção escolhida pelo usuário.
    opcao = input("Escolha: ")

    # Recebe o caminho ou nome do arquivo.
    caminho = input("Arquivo: ")

    # Se o usuário escolher 1, executa a criptografia.
    if opcao == "1":
        criptografar(caminho, fernet)

    # Se escolher 2, executa a descriptografia.
    elif opcao == "2":
        descriptografar(caminho, fernet)
