
# Importa datetime para trabalhar com datas e horários
# e timedelta para calcular intervalos de tempo.
from datetime import datetime, timedelta

# Importa defaultdict, que cria automaticamente uma lista
# quando uma chave ainda não existe no dicionário.
from collections import defaultdict


# Lista de eventos simulados de acesso ao sistema.
# Cada registro contém: IP, horário e tipo de evento.
EVENTOS = [
    ("192.168.1.10", "2026-11-17 10:00:00", "FAIL"),
    ("192.168.1.10", "2026-11-17 10:00:10", "FAIL"),
    ("192.168.1.10", "2026-11-17 10:00:20", "FAIL"),
    ("192.168.1.10", "2026-11-17 10:00:30", "SUCCESS"),

    ("192.168.1.20", "2026-11-17 10:01:00", "SUCCESS"),
    ("192.168.1.30", "2026-11-17 10:02:00", "FAIL")
]


# Função responsável por analisar e correlacionar os eventos.
def correlacionar(eventos):

    # Cria um dicionário em que cada IP terá uma lista de eventos.
    dados = defaultdict(list)

    # Percorre todos os eventos recebidos.
    for ip, horario, tipo in eventos:

        # Converte o horário, que está como texto (string),
        # para um objeto datetime.
        momento = datetime.strptime(
            horario, "%Y-%m-%d %H:%M:%S"
        )

        # Armazena o horário e o tipo do evento
        # dentro da lista correspondente ao IP.
        dados[ip].append((momento, tipo))

    # Exibe o título da análise.
    print("\nANÁLISE DE CORRELAÇÃO")

    # Percorre cada IP e seus respectivos registros.
    for ip, registros in dados.items():

        # Organiza os registros em ordem cronológica.
        registros.sort()

        # enumerate permite percorrer os registros
        # obtendo também a posição (índice) de cada um.
        for i, (momento, tipo) in enumerate(registros):

            # Se o evento não for um login bem-sucedido,
            # ignora e passa para o próximo registro.
            if tipo != "SUCCESS":
                continue

            # Calcula o horário de cinco minutos antes
            # do login bem-sucedido.
            inicio = momento - timedelta(minutes=5)

            # Conta quantas falhas aconteceram antes do sucesso,
            # dentro do intervalo de cinco minutos.
            falhas = sum(
                1
                for horario, evento in registros[:i]

                # Verifica se o evento está dentro do intervalo
                # e se o tipo dele é FAIL.
                if inicio <= horario < momento
                and evento == "FAIL"
            )

            # Se houver três ou mais falhas, gera um alerta.
            if falhas >= 3:

                print("\n[ALERTA DE SEGURANÇA]")
                print("IP:", ip)
                print("Falhas anteriores:", falhas)
                print("Evento posterior: Login bem-sucedido")
                print("Possível comprometimento de conta.")


# Verifica se o arquivo está sendo executado diretamente.
if __name__ == "__main__":

    # Chama a função e envia a lista de eventos para análise.
    correlacionar(EVENTOS)
