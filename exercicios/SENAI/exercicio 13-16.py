
# Importa a biblioteca os, que permite interagir com o sistema operacional
import os

# Define o nome da pasta que será criada
nome_da_pasta = "relatorios"

# Verifica se a pasta NÃO existe no diretório atual
if not os.path.exists(nome_da_pasta):

    # Cria a pasta com o nome informado
    os.mkdir(nome_da_pasta)

    # Exibe uma mensagem confirmando a criação
    print(f"A pasta '{nome_da_pasta}' foi criada!")

else:
    # Executa caso a pasta já exista
    print(f"A pasta '{nome_da_pasta}' já existe.")
