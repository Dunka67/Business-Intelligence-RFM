import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

def criando_conexao():
    load_dotenv()
    usuario = os.getenv('DB_USER')
    senha = os.getenv('DB_PASS')
    host = os.getenv('DB_HOST')
    banco = os.getenv('SCHEMA')
    
    string_conexao = f'mysql+pymysql://{usuario}:{senha}@{host}/{banco}'
    engine = create_engine(string_conexao)
    
    return engine