
# Importa a biblioteca os para trabalhar com arquivos e diretórios
import os

# Solicita ao usuário o nome do arquivo que deseja excluir
arquivo_para_deletar = input("Qual arquivo você deseja deletar? ")

# Verifica se o arquivo informado existe no diretório atual
if os.path.exists(arquivo_para_deletar):

    # Remove (deleta) o arquivo informado
    os.remove(arquivo_para_deletar)

    # Exibe uma mensagem confirmando a exclusão
    print(f"O arquivo '{arquivo_para_deletar}' foi deletado.")

else:
    # Executa caso o arquivo não seja encontrado
    print(f"O arquivo '{arquivo_para_deletar}' não foi encontrado.")
