
# Importa a biblioteca os para trabalhar com arquivos e pastas
import os

# Solicita ao usuário o nome de um arquivo ou pasta
nome = input("Digite o nome de um arquivo ou pasta para verificar: ")

# Verifica se o arquivo ou pasta existe no diretório atual
if os.path.exists(nome):

    # Executa se o caminho informado existir
    print(f"Sim, '{nome}' existe no diretório atual.")

else:
    # Executa se o caminho informado não existir
    print(f"Não, '{nome}' não foi encontrado no diretório atual.")
