import requests
import pandas as pd

#--

url = "https://archive-api.open-meteo.com/v1/archive"

parametros = {
    "latitude": -15.78,
    "longitude": -47.93,
    "start_date": "2025-01-01",
    "end_date": "2025-12-31",

    "daily": [
        "temperature_2m_max",
        "temperature_2m_min",
        "temperature_2m_mean",
        "apparent_temperature_max",
        "apparent_temperature_min",
        "apparent_temperature_mean",
        "sunrise",
        "sunset",
        "daylight_duration",
        "sunshine_duration",
        "precipitation_sum",
        "rain_sum",
        "snowfall_sum",
        "precipitation_hours",
        "wind_speed_10m_max",
        "wind_gusts_10m_max",
        "wind_direction_10m_dominant",
        "shortwave_radiation_sum",
        "et0_fao_evapotranspiration",
        "weather_code"
    ],

    "timezone": "America/Sao_Paulo"
}

# --

try:
    resposta = requests.get(url, params=parametros, timeout=30)

    resposta.raise_for_status()

 
    
   
except requests.exceptions.RequestException as erro:
    print(f"ERRO: Não Foi Possivel Encontrar A API")
    print(f"Detalhes: {erro}")


    # --

else:

    dados = resposta.json()
    
    df = pd.DataFrame(dados["daily"])

    print(df)


    print(" --")
    
    print("-- Analisarmos O Tamanho Ea Quantidade De Colunas  -- ")
    
    print(df.shape)
    
    print(" --")
    
    print("-- Analisarmos Se O Df Tem Algum Valor Nulo --")
    
    print(df.isnull().sum())

    print(f"Dados Coletados: {len(df)} linhas e {len(df.columns)} de colunas.")
    
    print("-- ")


    if "daily" not in dados:
        print("ERRO: A API não retornou os dados diários.")
    else: 
        print("A API retornou  os dados diários!")






    df.to_csv("dados_brutos.csv", index=False)
    
    print("API coletada Com SUCESSO! ")

    # --