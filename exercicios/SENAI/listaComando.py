
import tkinter as tk  # Importa a biblioteca Tkinter para criar interfaces gráficas
from tkinter import messagebox  # Importa as caixas de mensagens de aviso


# FUNÇÃO PARA ADICIONAR CONTATOS
def adicionar_contato():

    # .get() captura o conteúdo digitado nos campos de entrada
    nome = entry_nome.get()
    telefone = entry_telefone.get()

    # Verifica se os dois campos foram preenchidos
    if nome and telefone:

        # Insere o contato no final da lista
        # tk.END indica a última posição disponível
        lista_contatos.insert(tk.END, f"{nome} - {telefone}")

        # Limpa o campo de nome após adicionar o contato
        # delete(0, tk.END) apaga desde o primeiro caractere até o final
        entry_nome.delete(0, tk.END)

        # Limpa o campo de telefone
        entry_telefone.delete(0, tk.END)

    else:
        # Exibe uma mensagem de aviso caso algum campo esteja vazio
        messagebox.showwarning(
            "Aviso",
            "Por favor, preencha nome e telefone."
        )


# FUNÇÃO PARA REMOVER CONTATOS
def remover_contato():

    try:
        # curselection() retorna os índices dos itens selecionados
        # [0] pega o índice do primeiro item selecionado
        indice_selecionado = lista_contatos.curselection()[0]

        # Remove da lista o contato que está no índice selecionado
        lista_contatos.delete(indice_selecionado)

    except IndexError:
        # Se nenhum contato estiver selecionado, ocorre IndexError
        # Exibe uma mensagem solicitando que o usuário selecione um contato
        messagebox.showwarning(
            "Aviso",
            "Por favor, selecione um contato para remover."
        )


# ==========================================
# CONFIGURAÇÃO DA JANELA PRINCIPAL
# ==========================================

# Cria a janela principal da aplicação
janela = tk.Tk()

# Define o título exibido na parte superior da janela
janela.title("Lista de Contatos")


# ==========================================
# FRAME PARA OS CAMPOS DE ENTRADA
# ==========================================

# Cria um Frame para agrupar os campos de nome e telefone
frame_inputs = tk.Frame(janela)

# Posiciona o Frame na janela
# padx = espaçamento horizontal
# pady = espaçamento vertical
frame_inputs.pack(padx=10, pady=10)


# Cria um texto indicando o campo de nome
tk.Label(frame_inputs, text="Nome:").grid(row=0, column=0)

# Cria uma caixa de entrada para o nome
# width define a largura do campo
entry_nome = tk.Entry(frame_inputs, width=20)

# Posiciona o campo de nome na primeira linha e segunda coluna
entry_nome.grid(row=0, column=1)


# Cria um texto indicando o campo de telefone
tk.Label(frame_inputs, text="Telefone:").grid(row=1, column=0)

# Cria uma caixa de entrada para o telefone
entry_telefone = tk.Entry(frame_inputs, width=20)

# Posiciona o campo de telefone na segunda linha e segunda coluna
entry_telefone.grid(row=1, column=1)


# ==========================================
# FRAME PARA OS BOTÕES
# ==========================================

# Cria um Frame para agrupar os botões
frame_botoes = tk.Frame(janela)

# Posiciona o Frame na janela
frame_botoes.pack(pady=5)


# Cria o botão Adicionar
# command conecta o botão à função adicionar_contato
tk.Button(
    frame_botoes,
    text="Adicionar",
    command=adicionar_contato
).pack(side=tk.LEFT, padx=5)


# Cria o botão Remover
# command conecta o botão à função remover_contato
tk.Button(
    frame_botoes,
    text="Remover",
    command=remover_contato
).pack(side=tk.LEFT, padx=5)


# ==========================================
# LISTA PARA EXIBIR OS CONTATOS
# ==========================================

# Cria uma Listbox para mostrar os contatos cadastrados
# width = largura da lista
# height = quantidade de linhas visíveis
lista_contatos = tk.Listbox(janela, width=40, height=10)

# Posiciona a lista na janela com espaçamentos
lista_contatos.pack(padx=10, pady=10)


# ==========================================
# INICIALIZAÇÃO DA APLICAÇÃO
# ==========================================

# Mantém a janela aberta e aguardando as ações do usuário
janela.mainloop()
