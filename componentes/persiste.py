from sqlalchemy import create_engine, Column, String, Integer, DateTime, Float
from sqlalchemy.orm import declarative_base
from datetime import datetime
import uuid

# 1. Configuração da Conexão com o Banco de Dados
# 
# ATENÇÃO: Substitua os dados da URI de conexão ('usuario', 'senha', 'host', 'porta', 'nome_do_banco')
# pela sua configuração real do PostgreSQL.
DATABASE_URL = "postgresql+psycopg2://myuser:mypassword@localhost:15432/mydatabase"

# Cria a engine (motor de conexão)
engine = create_engine(DATABASE_URL)

# 2. Definição da Base Declarativa
# Base é a classe a partir da qual todas as classes de modelo devem herdar
Base = declarative_base()

# 3. Definição do Modelo (Tabela)
class Pedido(Base):
    """
    Modelo SQLAlchemy para a tabela 'pedidos'.
    Mapeia os campos do dicionário para colunas do PostgreSQL.
    """
    __tablename__ = 'pedidos'
    id = Column(Integer, primary_key=True, autoincrement=True)
    order_id = Column(String(36))    
    dish = Column(String(100), nullable=False)     
    area = Column(String(100))    
    ts = Column(DateTime, nullable=False)    
    prep_time_min = Column(Integer)    
    queue_len = Column(Integer)    
    assigned_driver = Column(String(10), index=True)    
    delivery_distance_km = Column(Float)

    def __repr__(self):
        return f"<Pedido(order_id='{self.order_id}', dish='{self.dish}', area='{self.area}')>"

# 4. Função para Criar a Tabela
def criar_tabela_pedidos():
    """
    Cria a tabela 'pedidos' no banco de dados, se ela ainda não existir.
    """
    try:        
        Base.metadata.create_all(engine)
        print("Tabela 'pedidos' criada com sucesso no PostgreSQL.")
    except Exception as e:
        print(f"Erro ao criar a tabela: {e}")

# 5. Execução
def insert_pedido(dados):    
        
    from sqlalchemy.orm import Session   

    # Conversão do campo 'ts' (timestamp) para objeto datetime
    dados['ts'] = datetime.fromisoformat(dados['ts'])
    
    # Criação de uma sessão
    with Session(engine) as session:
        # Cria um objeto Pedido com os dados
        novo_pedido = Pedido(**dados)
        
        # Adiciona à sessão
        session.add(novo_pedido)
        
        # Confirma (persiste) no banco de dados
        try:
            session.commit()
            print(f"Registro inserido: {novo_pedido}")
        except Exception as e:
            session.rollback()
            print(f"Erro ao inserir o registro (pode ser Primary Key duplicada): {e}")