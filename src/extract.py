import requests

URL = "https://brasilapi.com.br/api/pix/v1/participants"


def extrair_participantes():
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as erro:
        raise Exception(f"Erro ao consultar a API: {erro}")


dados = extrair_participantes()

print(f"Quantidade de participantes: {len(dados)}")