# Cria uma função responsável por mostrar a tabuada
def mostrar_tabuada():

    # Cria um laço que percorre os números de 0 até 10
    for i in range(11):

        # Multiplica o número 7 pelo valor atual de i
        total = 7 * i

        # Exibe a multiplicação e seu resultado
        print(f"{7} x {i} = {total}")


# Chama a função para executar a tabuada
mostrar_tabuada()