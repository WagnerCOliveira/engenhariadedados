from kafka import KafkaProducer
import json
import time
import pandas as pd

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v:
        json.dumps(v).encode('utf-8')
)

df = pd.read_csv('./dark_kitchen.csv')
total_linhas = len(df)
linhas_enviadas = 0

for index, row in df.iterrows():
    # Converte a linha do DataFrame em um dicionário (nosso "evento")
    evento = row.to_dict()
    
    # Envia o evento. O key pode ser usado para garantir a ordem/partição, 
    # mas o value é o dado JSON serializado.
    producer.send('meu_topico_tickets', value=evento)
    linhas_enviadas += 1
    if linhas_enviadas % 100 == 0:
        print(f"  > Progresso: {linhas_enviadas}/{total_linhas} eventos enviados.")

    producer.send('meu_topico_tickets', value=evento)
    print(f"Enviado: {evento}")
    time.sleep(1)

producer.flush()

