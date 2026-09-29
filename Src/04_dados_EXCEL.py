import sqlite3 as sql

import pandas as pd


conexao = sql.connect("/storage/emulated/0/DADOS CLIMÁTICOS/database/clima.db")

print("concluido!")


query1 = """

SELECT
    time,


    temperature_2m_mean AS temperatura_atual,
    LAG(temperature_2m_mean, 7) OVER (ORDER BY time) AS temperatura_7d_atras,

temperature_2m_mean - LAG(temperature_2m_mean, 7) OVER (ORDER BY time) as Diff_Temperatura_7d,

    LAG(temperature_2m_mean, 21) OVER (ORDER BY time) AS temperatura_21d_atras,

temperature_2m_mean - LAG(temperature_2m_mean, 21) OVER (ORDER BY time) as Diff_Temperatura_21d,


    LAG(temperature_2m_mean, 56) OVER (ORDER BY time) AS temperatura_56d_atras,

temperature_2m_mean - LAG(temperature_2m_mean, 56) OVER (ORDER BY time) as Diff_Temperatura_56d,

    
    precipitation_sum AS chuva_atual,
    LAG(precipitation_sum, 7) OVER (ORDER BY time) AS chuva_7d_atras,

precipitation_sum - LAG(precipitation_sum, 
7) OVER (ORDER BY time) as Diff_chuva_7d,


    LAG(precipitation_sum, 21) OVER (ORDER BY time) AS chuva_21d_atras,

precipitation_sum - LAG(precipitation_sum, 
21) OVER (ORDER BY time) as Diff_chuva_d21,


    LAG(precipitation_sum, 56) OVER (ORDER BY time) AS chuva_56d_atras,

precipitation_sum - LAG(precipitation_sum, 
56) OVER (ORDER BY time) as Diff_chuva_d56,

    
    sunshine_duration AS sol_atual,
    LAG(sunshine_duration, 7) OVER (ORDER BY time) AS sol_7d_atras,

sunshine_duration  - LAG(sunshine_duration, 
7) OVER (ORDER BY time) as Diff_Sol_d7,


    LAG(sunshine_duration, 21) OVER (ORDER BY time) AS sol_21d_atras,

sunshine_duration  - LAG(sunshine_duration, 
21) OVER (ORDER BY time) as Diff_Sol_d21,


    LAG(sunshine_duration, 56) OVER (ORDER BY time) AS sol_56d_atras,

sunshine_duration  - LAG(sunshine_duration, 
56) OVER (ORDER BY time) as Diff_Sol_d56

FROM clima
ORDER BY time


"""


# ----------------------------------



query2 = """

with clima_cls as (
SELECT *, precipitation_sum AS chuva, 

 CASE WHEN precipitation_sum =  0 then "não_choveu"

when  precipitation_sum < 2 then "choveu_pouco"


  when precipitation_sum < 18
  then "choveu_moderado"
 
when precipitation_sum >= 18 Then "choveu_muito"

 END  as status_chuva

 FROM clima

)

SELECT status_chuva, precipitation_sum / sum(precipitation_sum) OVER () * 100 as porcent  FROM clima_cls

"""

query3 = """

with clima_cls as (
SELECT *, precipitation_sum AS chuva, 

 CASE WHEN precipitation_sum =  0 then "não_choveu"

when  precipitation_sum < 2 then "choveu_pouco"


  when precipitation_sum < 18
  then "choveu_moderado"
 
when precipitation_sum >= 18 Then "choveu_muito"

 END  as status_chuva

 FROM clima

)


SELECT month as month, status_chuva,COUNT(*) AS quantidade_dias, COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (PARTITION BY month) AS porcentagem_dias
FROM clima_cls
GROUP BY status_chuva, month;

"""

query4 = """

with dia_sol as (

SELECT month, day,  sunshine_duration , sunshine_duration / daylight_duration * 100 as dia_sol from clima

GROUP BY month , day

)


SELECT month, day,  dia_sol ,100 - dia_sol as dia_sem_sol FROM dia_sol
GROUP BY month, day;

"""

query5 = """

SELECT month,day,diferenca_rajada, CASE
 
WHEN diferenca_rajada >= 25 Then "diferenca_grande"

WHEN diferenca_rajada <= 14 Then "pequena_diferenca"

ELSE  "comum_diferenca"

END as faixa_rajada,

MAX(diferenca_rajada) OVER () as diferenca_maxima,
MIN(diferenca_rajada) over () as diferenca_minima



FROM clima

"""


resultado1 = pd.read_sql_query(query1, conexao)

print(resultado1)


resultado2 = pd.read_sql_query(query2, conexao)

print(resultado2)

resultado3 = pd.read_sql_query(query3, conexao)

print(resultado3)

resultado4 = pd.read_sql_query(query4, conexao)

print(resultado4)

resultado5 = pd.read_sql_query(query5, conexao)

print(resultado5)


# -------

querys = {

 "clima_diff" : query1,
 "classificacao_chuva" : query2,
 "porcent_chuva_dia" : query3,
 "dias_sol" : query4,
 "classificacao_diff_rajada" : query5


}


#----

with pd.ExcelWriter("dados_tratados.xlsx", engine="openpyxl") as writer:


    for nome, query in querys.items():
        resultado = pd.read_sql_query(query, conexao)
            
        resultado.to_excel(writer, sheet_name=nome, index=False)
        
        print("ARQUIVO CRIADO!")
