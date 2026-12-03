
# Solicita ao usuário que digite uma senha
senha = input("Digite sua senha: ")


# Exibe o cabeçalho do programa
print("\n================================")
print("       VERIFICADOR DE SENHAS")
print("================================")

# Informa que a análise está começando
print("\nAnalisando senha...\n")


# Verifica o tamanho da senha
# len() conta quantos caracteres existem na string
tamanho = len(senha)

if tamanho < 6:
    tamanho_status = "Inadequado"
else:
    tamanho_status = "Adequado"


# Verifica se a senha possui pelo menos um número
# isdigit() verifica se o caractere é um dígito numérico
tem_numero = any(caractere.isdigit() for caractere in senha)


# Verifica se a senha possui pelo menos uma letra
# isalpha() verifica se o caractere é uma letra
tem_letra = any(caractere.isalpha() for caractere in senha)


# Verifica se a senha possui pelo menos um caractere especial
# Consideramos especial qualquer caractere que não seja
# uma letra ou um número
tem_especial = any(
    not caractere.isalnum() for caractere in senha
)


# Exibe os resultados das verificações
print("Tamanho:", tamanho_status)
print("Números:", "Sim" if tem_numero else "Não")
print("Letras:", "Sim" if tem_letra else "Não")
print("Caracteres especiais:", "Sim" if tem_especial else "Não")


# Conta quantos critérios de segurança foram atendidos
pontuacao = 0

if tamanho >= 10:
    pontuacao += 1

if tem_numero:
    pontuacao += 1

if tem_letra:
    pontuacao += 1

if tem_especial:
    pontuacao += 1


# Classifica a senha de acordo com a pontuação
if pontuacao == 4:
    print("\nResultado: SENHA FORTE!")
elif pontuacao >= 2:
    print("\nResultado: SENHA MÉDIA!")
else:
    print("\nResultado: SENHA FRACA!")
