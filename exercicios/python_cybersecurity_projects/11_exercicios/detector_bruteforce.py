
# Importa defaultdict para criar listas automaticamente
# para cada endereço IP.
from collections import defaultdict

# Importa datetime para trabalhar com datas e horários
# e timedelta para calcular intervalos de tempo.
from datetime import datetime, timedelta


# Lista de registros simulados de tentativas de login.
# Cada registro contém: IP, horário e status.
LOGS = [
    ("192.168.1.10", "2026-11-17 10:00:00", "FAIL"),
    ("192.168.1.10", "2026-11-17 10:00:10", "FAIL"),
    ("192.168.1.10", "2026-11-17 10:00:20", "FAIL"),
    ("192.168.1.10", "2026-11-17 10:00:30", "FAIL"),
    ("192.168.1.20", "2026-11-17 10:01:00", "SUCCESS"),
]


# Função responsável por detectar possíveis ataques de força bruta.
# O limite padrão é de 3 tentativas.
def detectar_bruteforce(logs, limite=3):

    # Cria um dicionário em que cada IP terá uma lista de horários.
    tentativas = defaultdict(list)

    # Percorre todos os registros da lista LOGS.
    for ip, horario, status in logs:

        # Se o status não for FAIL, ignora o registro.
        if status != "FAIL":
            continue

        # Converte o horário de texto para um objeto datetime.
        momento = datetime.strptime(
            horario, "%Y-%m-%d %H:%M:%S"
        )

        # Armazena o horário da tentativa na lista correspondente ao IP.
        tentativas[ip].append(momento)

    # Percorre cada IP e sua lista de horários.
    for ip, horarios in tentativas.items():

        # Organiza os horários em ordem cronológica.
        horarios.sort()

        # Percorre os horários obtendo também o índice.
        for i, inicio in enumerate(horarios):

            # Define o final do intervalo: um minuto após o início.
            fim = inicio + timedelta(minutes=1)

            # Conta quantas tentativas aconteceram
            # entre o horário inicial e o final.
            quantidade = sum(
                inicio <= h <= fim for h in horarios
            )

            # Verifica se a quantidade atingiu o limite estabelecido.
            if quantidade >= limite:

                # Exibe o alerta de possível ataque.
                print(f"ALERTA: possível força bruta!")
                print(f"IP: {ip}")
                print(f"Tentativas: {quantidade}")

                # Interrompe a análise desse IP,
                # pois o alerta já foi identificado.
                break


# Chama a função e envia os registros para análise.
detectar_bruteforce(LOGS)
