import requests

def buscar_coordenadas(cidade):
    url = "https://geocoding-api.open-meteo.com/v1/search"
    parametros = {"name": cidade, "count": 1, "language": "pt"}

    resposta = requests.get(url, params=parametros)
    dados = resposta.json()

    if "results" not in dados:
        return None

    resultado = dados["results"][0]
    return {
        "nome": resultado["name"],
        "pais": resultado["country"],
        "latitude": resultado["latitude"],
        "longitude": resultado["longitude"]
    }


def buscar_clima(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast"
    parametros = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,apparent_temperature,weathercode",
        "timezone": "auto"
    }

    resposta = requests.get(url, params=parametros)
    dados = resposta.json()
    return dados["current"]


def descricao_clima(codigo):
    tabela = {
        0: "Céu limpo ☀️",
        1: "Principalmente limpo 🌤️",
        2: "Parcialmente nublado ⛅",
        3: "Nublado ☁️",
        45: "Neblina 🌫️",
        48: "Neblina com geada 🌫️",
        51: "Garoa leve 🌦️",
        61: "Chuva leve 🌧️",
        63: "Chuva moderada 🌧️",
        65: "Chuva forte 🌧️",
        80: "Pancadas de chuva 🌦️",
        95: "Tempestade ⛈️",
    }
    return tabela.get(codigo, "Clima desconhecido")


# Programa principal
print("=== Consulta de Clima ===\n")

cidade = input("Digite o nome da cidade: ")

print("\nBuscando...")

local = buscar_coordenadas(cidade)

if local is None:
    print("Cidade não encontrada. Verifique o nome e tente novamente.")
else:
    clima = buscar_clima(local["latitude"], local["longitude"])

    temperatura = clima["temperature_2m"]
    sensacao = clima["apparent_temperature"]
    codigo = clima["weathercode"]

    print(f"\n📍 {local['nome']}, {local['pais']}")
    print(f"🌡️  Temperatura: {temperatura}°C")
    print(f"🤔 Sensação térmica: {sensacao}°C")
    print(f"🌤️  Clima: {descricao_clima(codigo)}")