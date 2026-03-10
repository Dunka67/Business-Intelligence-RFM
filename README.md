# Business Intelligence RFM Dashboard

[Read em Português](#-português) | [Read in English](#-english)

---

## English

### Overview
This project is an end-to-end Data Engineering and Business Intelligence solution for customer segmentation using the RFM (Recency, Frequency, Monetary) model. It processes raw transactional data, cleans it directly in the database using SQL Views, and serves the analytical results via an interactive web dashboard.

### Architecture (ELT Pipeline)
Unlike traditional ETL, this project implements an **ELT (Extract, Load, Transform)** architecture:
1. **Extract & Load:** Python extracts over 500k rows of raw transactional data from a CSV file and loads it directly into a MySQL database.
2. **Transform (In-Database):** Complex business rules and data cleaning are handled entirely within the MySQL engine using Common Table Expressions (CTEs) and Views.
3. **Serve:** A Streamlit frontend consumes the materialized View to display business metrics and interactive charts, caching results to optimize server load.

### Tech Stack
* **Database:** MySQL (Views, CTEs, Window Functions like NTILE)
* **Backend:** Python, SQLAlchemy, python-dotenv
* **Frontend:** Streamlit, Pandas, Plotly Express

### How to Run
1. Clone the repository.
2. Create a `.env` file with your database credentials (`DB_USER`, `DB_PASS`, `DB_HOST`, `SCHEMA`).
3. Run the initial load script to populate the database: `python src/carga_inicial.py`.
4. Execute the SQL scripts in your database to create the required Views.
5. Start the Streamlit server: `python -m streamlit run app.py`.

---

## Português

### Visão Geral
Este projeto é uma solução de ponta a ponta de Engenharia de Dados e Business Intelligence para segmentação de clientes usando a matriz RFM (Recência, Frequência, Monetarização). Ele processa dados transacionais brutos, realiza a limpeza diretamente no banco de dados através de Views SQL e exibe os resultados analíticos em um dashboard web interativo.

### Arquitetura (Pipeline ELT)
Diferente do ETL tradicional, este projeto implementa a arquitetura **ELT (Extract, Load, Transform)**:
1. **Extração e Carga:** Um script Python extrai mais de 500 mil linhas de dados brutos de um CSV e faz a inserção em massa em um banco MySQL.
2. **Transformação (No Banco):** As regras de negócio e a limpeza de lixo (outliers, cancelamentos) são processadas 100% pelo motor relacional do banco, utilizando CTEs, Funções de Janela (NTILE) e Views.
3. **Apresentação:** O front-end em Streamlit consome a View tratada para exibir KPIs financeiros e gráficos interativos, utilizando cache de memória para proteger o banco de dados.

### Tecnologias Utilizadas
* **Banco de Dados:** MySQL (Views, CTEs, Agregações avançadas)
* **Back-end:** Python, SQLAlchemy, python-dotenv
* **Front-end:** Streamlit, Pandas, Plotly Express

### Como Executar
1. Clone este repositório.
2. Crie um arquivo `.env` na raiz do projeto com suas credenciais (`DB_USER`, `DB_PASS`, `DB_HOST`, `SCHEMA`).
3. Rode o script de ingestão para popular o banco: `python src/carga_inicial.py`.
4. Execute os scripts SQL fornecidos no seu SGBD para criar as Views de limpeza e segmentação.
5. Inicie a aplicação web: `python -m streamlit run app.py`.