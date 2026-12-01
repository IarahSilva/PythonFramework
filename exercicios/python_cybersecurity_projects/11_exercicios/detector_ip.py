
# Importa ipaddress para validar endereços IP.
import ipaddress

# Importa json para trabalhar com dados no formato JSON.
import json


# Conjunto (set) contendo os IPs considerados suspeitos.
# IOC significa Indicator of Compromise.
IOC = {
    "203.0.113.10",
    "198.51.100.20",
    "192.0.2.50"
}


# Lista de registros de conexão que serão analisados.
logs = [
    "Conexão recebida de 192.168.1.10",
    "Conexão recebida de 203.0.113.10",
    "Conexão recebida de 198.51.100.20",
    "Conexão recebida de 10.0.0.5"
]


# Função responsável por extrair e validar os IPs de um texto.
def extrair_ips(texto):

    # Cria uma lista vazia para armazenar os IPs encontrados.
    encontrados = []

    # Divide o texto em palavras, utilizando os espaços como separadores.
    for palavra in texto.split():

        # Remove pontuações que podem estar junto ao endereço IP.
        ip = palavra.strip(".,:;()[]")

        try:

            # Verifica se a palavra representa um endereço IP válido.
            ipaddress.ip_address(ip)

            # Se for válido, adiciona o endereço à lista.
            encontrados.append(ip)

        # Se o endereço não for válido, ocorre ValueError.
        except ValueError:

            # Ignora a palavra inválida e continua a análise.
            pass

    # Retorna a lista de IPs encontrados.
    return encontrados


# Função responsável por analisar os registros e identificar IPs suspeitos.
def analisar(registros):

    # Cria uma lista para armazenar os alertas encontrados.
    alertas = []

    # Percorre cada linha dos registros.
    for linha in registros:

        # Extrai os endereços IP presentes na linha.
        for ip in extrair_ips(linha):

            # Verifica se o IP encontrado está no conjunto IOC.
            if ip in IOC:

                # Se estiver, registra o IP e a linha correspondente.
                alertas.append({
                    "ip": ip,
                    "registro": linha
                })

    # Exibe o título do relatório.
    print("RELATÓRIO DE INDICADORES")

    # Percorre todos os alertas encontrados.
    for alerta in alertas:

        # Exibe o endereço IP suspeito.
        print("IP suspeito:", alerta["ip"])

        # Exibe a linha do log em que o IP foi encontrado.
        print("Registro:", alerta["registro"])

        # Imprime um separador entre os alertas.
        print("---")

    # Exibe a quantidade total de alertas.
    print("Total de alertas:", len(alertas))


# Executa a análise enviando a lista de logs.
analisar(logs)
