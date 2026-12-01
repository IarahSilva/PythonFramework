
# Define uma função chamada registrador
# Recebe dois parâmetros: nome e setor, ambos do tipo string (str)
def registrador(nome: str, setor: str):

    # Docstring: documentação que explica a finalidade da função
    """
    Registra e exibe os dados do colaborador premiado.

    Args:
        nome (str): Nome do colaborador.
        setor (str): Setor em que o colaborador trabalha.
    """

    # Exibe o nome do colaborador e o setor ao qual pertence
    print(f"O nome do colaborador premiado é: {nome}. E ela(e) faz parte do setor {setor}!")


# Chama a função passando os argumentos pelo nome (argumentos nomeados)
registrador(nome="Iara", setor="Adm")
