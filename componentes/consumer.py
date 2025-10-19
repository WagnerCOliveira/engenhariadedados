from kafka import KafkaConsumer
import json
import os
import duckdb    

from persiste import *

consumer = KafkaConsumer(
    'meu_topico_tickets', # Nome do tópico que você quer consumir
    bootstrap_servers='localhost:9092',
    auto_offset_reset='earliest', # Começa a ler desde o início se não houver offset salvo
    enable_auto_commit=True, # Confirma automaticamente os offsets
    group_id='meu-grupo-de-consumo', # Um identificador para o grupo de consumidores
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

print("Consumer iniciado. Aguardando mensagens...")


if os.path.exists('pedidos.db'):
    print("Banco duckdb ja existe !!!")    

else:
    print("Criando banco de dados e tabela 'orders' no DuckDB !!!")
    try:
        # 2. Conexão com o DuckDB                    
        con = duckdb.connect('pedidos.db')
        
        # 3. SQL para Criação da Tabela
        create_table_sql = """
        CREATE TABLE orders (            
            order_id UUID,
            dish VARCHAR,
            area VARCHAR,
            ts TIMESTAMP,
            prep_time_min INTEGER,
            queue_len INTEGER,
            assigned_driver VARCHAR,
            delivery_distance_km DOUBLE
        );
        """
        
        # Cria a tabela
        con.execute(create_table_sql)
        print("Tabela 'orders' criada com sucesso no DuckDB.")
        
        print("Criando e tabela 'pedidos' no Postgres !!!")
        
        criar_tabela_pedidos()
        
        print("Tabela 'pedidos' criada com sucesso no Postgres.")
        
    except Exception as e:
        print(f"Ocorreu um erro: {e}")
            
    finally:
        # Fecha a conexão
        con.close()

# Loop para consumir as mensagens inserir duckDB e Postgresql
try:
    for message in consumer:
        # A mensagem.value já é um dicionário Python devido ao deserializer
        ticket = message.value

        print("="*30)
        print(f"Tópico: {message.topic}")
        print(f"Partição: {message.partition}")
        print(f"Offset: {message.offset}")
        print(f"Chave (key): {message.key}")                
        print(f"ID do Ticket: {ticket.get('ticket_id')}")
        print(f"Mensagem: {ticket.get('mensagem')}")
        print("="*30)          
            
        con = duckdb.connect('pedidos.db')       

        # 4. SQL para Inserção com Placeholders (?)
        columns = ', '.join(ticket.keys())
        placeholders = ', '.join(['?'] * len(ticket))
        insert_sql = f"INSERT INTO orders ({columns}) VALUES ({placeholders})"

        # 5. Tupla de Valores
        values = tuple(ticket.values())

        try:            

            # Insere o registro duckDB
            con.execute(insert_sql, values)
            print(f"Registro inserido com sucesso duckDB !!!")

            # Verifica a inserção
            # result = con.execute("SELECT * FROM orders").fetchdf()
            # print("\n Dados na tabela após o INSERT:")
            # print(result)
            
            # Insere o registro Postgresql
            insert_pedido(dados=ticket)
            print(f"Registro inserido com sucesso Postgresql !!!")

        except Exception as e:
            print(f"Ocorreu um erro: {e}")

        finally:
            # Fecha a conexão
            con.close()

        
except KeyboardInterrupt:
    print("\nParando o consumer...")
finally:
    consumer.close()
    print("Consumer encerrado.")
