
# Importa a biblioteca os para trabalhar com arquivos e diretórios
import os

# O '.' representa o diretório atual (pasta onde o programa está sendo executado)

# Lista todos os arquivos e pastas existentes no diretório atual
conteudo_diretorio = os.listdir('.')

# Exibe um título na tela
print("--- Conteúdo do Diretório Atual ---")

# Percorre cada elemento encontrado no diretório
for item in conteudo_diretorio:

    # Exibe o nome de cada arquivo ou pasta
    print(item)
