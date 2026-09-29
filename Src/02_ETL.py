import pandas as pd 




df = pd.read_csv("dados_brutos.csv")

print(df)

print(df.columns)

df["latitude"] = -15.78
df["longitude"] = -47.93
df["cidade"] = "Brasília"
df["estado"] = "Distrito Federal"
df["pais"] = "Brasil"

# -- Vendo Dados nulos e Duplicados --

df = df.drop_duplicates()

df = df.dropna()


# -- criando colunas de tempo --


df["time"] = pd.to_datetime(df["time"])



df["month"] = df["time"].dt.month


df["day_of_week"] = df["time"].dt.dayofweek

df["month_name"] = df["time"].dt.month_name()


df["year"] = df["time"].dt.year

df["day"] = df["time"].dt.day


#-- 


# -- calcular as colunas --


df["sunrise"] = pd.to_datetime(df["sunrise"])


df["sunset"] = pd.to_datetime(df["sunset"])

df["horario_diff"] = df["sunset"] - df["sunrise"]


df["sunshine_insolacao"] = df["sunshine_duration"] / df["daylight_duration"] * 100



df["amplitude_termica"] = df["temperature_2m_max"] -df["temperature_2m_min"]

df["diferenca_sensacao"] = df["apparent_temperature_mean"]- df["temperature_2m_mean"]

df["dia_chuvoso"] = (df["rain_sum"] > 0).astype(int)

df["precipitacao_por_hora"] = (
    df["precipitation_sum"] /
    df["precipitation_hours"].replace(0, 1)
)

df["diferenca_rajada"] = ( df["wind_gusts_10m_max"]
- df["wind_speed_10m_max"]
)

df["faixa_amplitude"] = pd.cut(
    df["amplitude_termica"],
    bins=[-float("inf"), 5, 10, 15, float("inf")],
    labels=["Baixa", "Moderada", "Alta", "Muito alta"]
)









#-

# -- Validação final --

print(df.info())
print(df.isnull().sum())
print(df.duplicated().sum())
print(df.shape)

#-- 

#-- Load --

df.to_csv("dados_tratados.csv", index=False)


print("ETL concluido com sucesso!")