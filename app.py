import streamlit as st
import pandas as pd
import plotly.express as px
from src.conexao import criando_conexao 

st.set_page_config(page_title="Dashboard RFM", layout="wide")
st.title("Segmentação de Clientes - Análise RFM")

@st.cache_data
def carregar_dados():
    
    engine = criando_conexao()
    
    
    query = "SELECT * FROM vw_rfm_segmentacao ORDER BY rfm_segment ASC"
    
    
    df = pd.read_sql(query, con=engine)
    return df


df_rfm = carregar_dados()
df_rfm.columns = df_rfm.columns.str.strip()

print(df_rfm.columns.tolist())

st.write("Base de Dados Carregada do MySQL via View:")
st.dataframe(df_rfm.head(20))

total_clientes = len(df_rfm)
total_receita = df_rfm['valor_total_gasto'].sum()
ticket_medio = total_receita / df_rfm['total_pedidos'].sum()


st.markdown('--- Visão Geral da Empresa')

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(label='Total de Clientes', value=f'{total_clientes}'.replace(',', '.'))
with col2:
    st.metric(label=' Receita Total', value=f'{total_receita:,.2f}'.replace(',', '_')
              .replace('.', ',').replace('_', '.'))
with col3:
    st.metric(label='Ticket Médio', value=f'{ticket_medio:,.2f}'.replace(',', '_')
              .replace('.', ',').replace('_', '.'))
    
st.markdown('----')

df_counts = df_rfm['rfm_segment'].value_counts().reset_index()
df_counts.columns = ['rfm_segment', 'customer_id']

fig = px.bar(df_counts, x='rfm_segment', y='customer_id', 
             text='customer_id',
             title='Quantidade de Clientes por Segmento')


fig.update_traces(textposition='outside')
st.plotly_chart(fig, use_container_width=True)



st.markdown('---'*46)
df_valor = df_rfm.groupby('rfm_segment')['valor_total_gasto'].sum().reset_index()
fig2 = px.bar(df_valor, 
             x='rfm_segment', 
             y='valor_total_gasto', 
             title='Quantidade de Valores Totais por Segmento',
             color='rfm_segment')
fig2.update_traces(
    texttemplate='R$ %{y:,.2f}', 
    textposition='outside'
)


fig2.update_layout(
    yaxis_tickformat=',.2f',
    separators=',.'
)

st.plotly_chart(fig2, use_container_width=True, key='grafico_valor')

st.markdown('---')
st.markdown('### Investigação de Anomalias (Outliers)')

df_suspeitos = df_rfm[df_rfm['rfm_segment'] == '3. Novos Clientes']



df_top5 = df_suspeitos.sort_values(by='valor_total_gasto', ascending=False)


df_top5_exibicao = df_top5[['customer_id', 'valor_total_gasto']].head(5)
df_top5_exibicao['valor_total_gasto'] = df_top5_exibicao['valor_total_gasto'].apply(
    lambda x: f"R$ {x:,.2f}".replace(',', '_').replace('.', ',').replace('_', '.')
)

st.write('Top 5 Clientes com maior volume no Segmento: Novos')
st.dataframe(df_top5_exibicao)

