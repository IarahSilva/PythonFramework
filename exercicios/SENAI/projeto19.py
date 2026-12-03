

# Arquivo para a criação de times esportivos.
# Podem ser clubes de futebol, vôlei, basquete ou outras modalidades.


class Clubes:  # Cria uma classe que representa os clubes esportivos

    # CONSTRUTOR: define as características iniciais de cada objeto
    def __init__(self, nome: str, fundacao: int, corUniforme: str,
                 mascote: str, modalidade: str):

        self.nome = nome  # Nome do clube
        self.fundacao = fundacao  # Ano de fundação do clube
        self.corUniforme = corUniforme  # Cor do uniforme
        self.mascote = mascote  # Mascote do clube
        self.modalidade = modalidade  # Esporte praticado pelo clube

        # Atributos que armazenam informações e estatísticas
        self.campeonatos = 6  # Quantidade inicial de campeonatos
        self.jogos = 0  # Quantidade inicial de jogos
        self.vitorias = 0  # Quantidade inicial de vitórias
        self.derrotas = 0  # Quantidade inicial de derrotas

    # MÉTODOS: representam as ações que os objetos podem executar

    def ganhar(self):
        self.vitorias += 1  # Adiciona uma vitória ao clube

    def jogar(self):
        self.jogos += 1  # Adiciona uma partida ao total de jogos

    def perder(self):
        self.derrotas += 1  # Adiciona uma derrota ao clube

    def trocarUniforme(self):
        pass  # Ainda não possui implementação


# CRIAÇÃO DOS OBJETOS
# Cada variável recebe um clube diferente, criado a partir da classe Clubes.

time1 = Clubes("São Paulo", 1930, "Branco", "Santo Paulo", "Futebol")
time2 = Clubes("Capivariano", 1918, "Vermelho", "Leão", "Futebol")
time3 = Clubes("Palmeiras", 1800, "Verde", "Porco", "Futebol")
time4 = Clubes("Flamengo", 1895, "Vermelho", "Urubu", "Futebol")
time5 = Clubes("Fúria", 2017, "Preto", "Pantera", "CS2")


# REGISTRO DAS PARTIDAS E RESULTADOS

time1.jogar()  # Registra uma partida para o São Paulo
time2.jogar()  # Registra uma partida para o Capivariano

time1.perder()  # Registra uma derrota para o São Paulo
time2.ganhar()  # Registra uma vitória para o Capivariano


# EXIBIÇÃO DAS ESTATÍSTICAS

print(f"O time {time1.nome} tem {time1.vitorias} vitórias "
      f"e {time1.derrotas} derrotas.")

print(f"O time {time2.nome} tem {time2.vitorias} vitórias "
      f"e {time2.derrotas} derrotas.")

print()  # Pula uma linha no terminal
