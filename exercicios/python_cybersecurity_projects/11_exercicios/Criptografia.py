
# Importa json para converter dados Python em formato JSON
# e recuperar esses dados posteriormente.
import json

# Importa os recursos para verificar a existência de arquivos.
import os

# Importa Fernet para criptografar e descriptografar informações.
from cryptography.fernet import Fernet


# Nome do arquivo que armazenará a chave de criptografia.
ARQUIVO_CHAVE = "secret.key"

# Nome do arquivo que armazenará as senhas criptografadas.
ARQUIVO_DADOS = "senhas.enc"


# Função responsável por carregar ou gerar a chave.
def carregar_chave():

    # Verifica se o arquivo da chave ainda não existe.
    if not os.path.exists(ARQUIVO_CHAVE):

        # Gera uma nova chave criptográfica.
        chave = Fernet.generate_key()

        # Abre o arquivo para escrita em modo binário.
        with open(ARQUIVO_CHAVE, "wb") as f:

            # Grava a chave no arquivo.
            f.write(chave)

    # Abre o arquivo da chave em modo de leitura binária.
    with open(ARQUIVO_CHAVE, "rb") as f:

        # Lê a chave e cria um objeto Fernet.
        return Fernet(f.read())


# Função responsável por carregar as senhas armazenadas.
def carregar_senhas(fernet):

    # Verifica se o arquivo de dados existe.
    if not os.path.exists(ARQUIVO_DADOS):

        # Se não existir, retorna um dicionário vazio.
        return {}

    # Abre o arquivo criptografado para leitura binária.
    with open(ARQUIVO_DADOS, "rb") as f:

        # Lê os dados criptografados.
        dados = f.read()

    # Descriptografa os dados e converte o JSON
    # para uma estrutura de dados Python.
    return json.loads(fernet.decrypt(dados))


# Função responsável por salvar as senhas.
def salvar_senhas(fernet, senhas):

    # Converte o dicionário Python em texto JSON
    # e depois transforma esse texto em bytes.
    dados = json.dumps(senhas).encode()

    # Criptografa os dados utilizando a chave Fernet.
    criptografado = fernet.encrypt(dados)

    # Abre o arquivo para escrita binária.
    with open(ARQUIVO_DADOS, "wb") as f:

        # Grava os dados criptografados no arquivo.
        f.write(criptografado)


# Função principal que controla o funcionamento do programa.
def main():

    # Carrega a chave de criptografia.
    fernet = carregar_chave()

    # Recupera as senhas já armazenadas.
    senhas = carregar_senhas(fernet)

    # Mantém o menu funcionando até o usuário escolher sair.
    while True:

        # Exibe as opções disponíveis.
        print("\n1 - Adicionar senha")
        print("2 - Consultar senha")
        print("3 - Listar serviços")
        print("0 - Sair")

        # Recebe a opção escolhida pelo usuário.
        opcao = input("Escolha: ")

        # Se escolher 1, cadastra uma nova credencial.
        if opcao == "1":

            # Recebe o nome do serviço.
            servico = input("Serviço: ")

            # Recebe o nome de usuário.
            usuario = input("Usuário: ")

            # Recebe a senha do serviço.
            senha = input("Senha: ")

            # Armazena usuário e senha em um dicionário.
            # O nome do serviço é utilizado como chave.
            senhas[servico] = {
                "usuario": usuario,
                "senha": senha
            }

            # Salva todas as credenciais criptografadas.
            salvar_senhas(fernet, senhas)

            # Informa que o cadastro foi realizado.
            print("Credencial armazenada!")

        # Se escolher 2, consulta uma credencial.
        elif opcao == "2":

            # Solicita o nome do serviço.
            servico = input("Serviço: ")

            # Procura o serviço no dicionário.
            # Se não encontrar, retorna None.
            registro = senhas.get(servico)

            # Verifica se o registro foi encontrado.
            if registro:

                # Exibe o usuário armazenado.
                print("Usuário:", registro["usuario"])

                # Exibe a senha armazenada.
                print("Senha:", registro["senha"])

            else:

                # Informa que o serviço não foi encontrado.
                print("Serviço não encontrado.")

        # Se escolher 3, lista todos os serviços cadastrados.
        elif opcao == "3":

            # Percorre as chaves do dicionário senhas.
            for servico in senhas:

                # Exibe o nome de cada serviço.
                print("-", servico)

        # Se escolher 0, encerra o laço.
        elif opcao == "0":

            # Interrompe o while True.
            break


# Verifica se o arquivo está sendo executado diretamente.
if __name__ == "__main__":

    # Inicia o programa chamando a função principal.
    main()

#Credencial armazenada!