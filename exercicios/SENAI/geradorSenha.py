
import tkinter as tk  # Biblioteca para criar interfaces gráficas
from tkinter import ttk  # Importa componentes adicionais, como Combobox
import random  # Permite selecionar caracteres aleatórios
import string  # Fornece conjuntos prontos de letras, números e símbolos


# FUNÇÃO PARA GERAR A SENHA
def gerar_senha():

    try:
        # Obtém o comprimento escolhido na caixa de seleção
        # combo_comprimento.get() retorna o valor como texto
        # int() converte esse valor para número inteiro
        comprimento = int(combo_comprimento.get())

    except ValueError:
        # Se a conversão falhar, limpa o campo e mostra uma mensagem
        entry_senha.delete(0, tk.END)
        entry_senha.insert(0, "Comprimento inválido")
        return  # Encerra a função para não continuar a geração

    # Cria uma string vazia para armazenar os caracteres permitidos
    caracteres = ""

    # Verifica se a opção de letras maiúsculas está selecionada
    if var_maiusculas.get() == 1:

        # Adiciona todas as letras maiúsculas ao conjunto permitido
        caracteres += string.ascii_uppercase

    # Verifica se a opção de letras minúsculas está selecionada
    if var_minusculas.get() == 1:

        # Adiciona todas as letras minúsculas
        caracteres += string.ascii_lowercase

    # Verifica se a opção de números está selecionada
    if var_numeros.get() == 1:

        # Adiciona os números de 0 a 9
        caracteres += string.digits

    # Verifica se a opção de símbolos está selecionada
    if var_simbolos.get() == 1:

        # Adiciona símbolos como !, @, #, $, %, etc.
        caracteres += string.punctuation

    # Verifica se o usuário selecionou pelo menos uma categoria
    if not caracteres:

        # Limpa o campo de resultado
        entry_senha.delete(0, tk.END)

        # Informa que é necessário selecionar uma opção
        entry_senha.insert(0, "Selecione uma opção")

        return  # Encerra a função

    # Gera a senha:
    # random.choice() escolhe um caractere aleatório
    # O for repete esse processo pelo comprimento escolhido
    # "".join() junta todos os caracteres em uma única string
    senha = "".join(random.choice(caracteres) for _ in range(comprimento))

    # Limpa o campo onde a senha anterior estava exibida
    entry_senha.delete(0, tk.END)

    # Insere a nova senha gerada no campo de resultado
    entry_senha.insert(0, senha)


# ==========================================
# CONFIGURAÇÃO DA JANELA PRINCIPAL
# ==========================================

# Cria a janela principal do programa
janela = tk.Tk()

# Define o título da janela
janela.title("Gerador de Senhas")


# ==========================================
# FRAME PARA AGRUPAR AS OPÇÕES
# ==========================================

# Cria um Frame para organizar os componentes
# padx = espaçamento horizontal
# pady = espaçamento vertical
frame_opcoes = tk.Frame(janela, padx=10, pady=10)

# Posiciona o Frame na janela
frame_opcoes.pack()


# ==========================================
# SELEÇÃO DO COMPRIMENTO DA SENHA
# ==========================================

# Cria um texto identificando o campo de comprimento
tk.Label(frame_opcoes, text="Comprimento:").grid(
    row=0, column=0, sticky='w'
)

# Cria uma caixa de seleção com números de 8 até 24
# range(8, 25) gera números de 8 até 24
combo_comprimento = ttk.Combobox(
    frame_opcoes,
    values=[i for i in range(8, 25)]
)

# Define 12 como comprimento inicial selecionado
combo_comprimento.set(12)

# Posiciona a caixa de seleção
combo_comprimento.grid(row=0, column=1, sticky='w')


# ==========================================
# OPÇÃO: LETRAS MAIÚSCULAS
# ==========================================

# IntVar() cria uma variável inteira controlada pelo Tkinter
# value=1 significa que a opção começa selecionada
var_maiusculas = tk.IntVar(value=1)

# Cria uma caixa de seleção para letras maiúsculas
tk.Checkbutton(
    frame_opcoes,
    text="Letras Maiúsculas",
    variable=var_maiusculas
).grid(row=1, column=0, columnspan=2, sticky='w')


# ==========================================
# OPÇÃO: LETRAS MINÚSCULAS
# ==========================================

# A opção também começa selecionada
var_minusculas = tk.IntVar(value=1)

# Cria uma caixa de seleção para letras minúsculas
tk.Checkbutton(
    frame_opcoes,
    text="Letras Minúsculas",
    variable=var_minusculas
).grid(row=2, column=0, columnspan=2, sticky='w')


# ==========================================
# OPÇÃO: NÚMEROS
# ==========================================

# A opção começa selecionada
var_numeros = tk.IntVar(value=1)

# Cria uma caixa de seleção para números
tk.Checkbutton(
    frame_opcoes,
    text="Números",
    variable=var_numeros
).grid(row=3, column=0, columnspan=2, sticky='w')


# ==========================================
# OPÇÃO: SÍMBOLOS
# ==========================================

# Sem value=1, a variável começa com valor 0
# Portanto, a opção começa desmarcada
var_simbolos = tk.IntVar()

# Cria uma caixa de seleção para símbolos
tk.Checkbutton(
    frame_opcoes,
    text="Símbolos",
    variable=var_simbolos
).grid(row=4, column=0, columnspan=2, sticky='w')


# ==========================================
# BOTÃO PARA GERAR A SENHA
# ==========================================

# Cria um botão que executa gerar_senha() quando clicado
tk.Button(
    janela,
    text="Gerar Senha",
    command=gerar_senha
).pack(pady=5)


# ==========================================
# CAMPO PARA EXIBIR A SENHA
# ==========================================

# Cria um campo de texto para mostrar a senha gerada
# width = largura do campo
# font = fonte e tamanho das letras
entry_senha = tk.Entry(
    janela,
    width=30,
    font=("Courier", 12)
)

# Posiciona o campo na janela
entry_senha.pack(padx=10, pady=10)


# ==========================================
# INICIALIZAÇÃO DA APLICAÇÃO
# ==========================================

# Mantém a janela aberta e aguardando as interações do usuário
janela.mainloop()
