import pandas as pd
import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

usuario = os.getenv('DB_USER')
senha = os.getenv('DB_PASS')
host = os.getenv('DB_HOST')
banco = os.getenv('SCHEMA')

string_conexao = f'mysql+pymysql://{usuario}:{senha}@{host}/{banco}'

engine = create_engine(string_conexao, echo=True)

try: 
    with engine.connect() as conexao:
        print('conexao deu certo')
except Exception as e:
    print(e)

caminho_arquivo = 'dados/online_retail_II.csv'

df_bruto = pd.read_csv(caminho_arquivo, encoding='unicode_escape', parse_dates=['InvoiceDate'])
print(len(df_bruto))

df_bruto.to_sql(
    name='transacoes_brutas',
    con=engine,
    if_exists='append',
    index=False
)
