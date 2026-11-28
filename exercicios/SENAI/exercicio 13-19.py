
# Importa a biblioteca os para trabalhar com arquivos e diretórios
import os

# Define o nome atual do arquivo
nome_antigo = "rascunho.txt"

# Define o novo nome que será utilizado
nome_novo = "versao_final.txt"

# Verifica se o arquivo com o nome antigo existe
if os.path.exists(nome_antigo):

    # Renomeia o arquivo, substituindo o nome antigo pelo novo
    os.rename(nome_antigo, nome_novo)

    # Exibe uma mensagem confirmando que o arquivo foi renomeado
    print(f"O arquivo '{nome_antigo}' foi renomeado para '{nome_novo}'.")

else:
    # Executa caso o arquivo não seja encontrado
    print(f"Erro: O arquivo '{nome_antigo}' não foi encontrado.")
