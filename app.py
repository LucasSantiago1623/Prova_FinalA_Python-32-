import pandas as pd 
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Prova A Python", layout= "wide")
st.title("Prova A Python")
st.header("Carros")

path = r"H:\prova_python(32)\PROVA A\numero_veiculos.csv"

bruto = pd.read_csv(path, sep="," , decimal="." , header=None)

st.dataframe(bruto)

dados = bruto.iloc[3:36].copy()
dados.reset_index(drop=True, inplace=True)

@st.cache_data
def carregar_dados(caminho_arquivo):
    
    csv = pd.ExcelFile(caminho_arquivo)
    abas_estados = [sheet for sheet in csv.sheet_names if "(CV)" not in sheet]
    dados_totais = []


