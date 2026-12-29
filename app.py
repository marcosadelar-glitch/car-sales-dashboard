"""Dashboard de anúncios de carros usados nos EUA (Sprint 5 da TripleTen)."""

import pandas as pd
import plotly.express as px
import streamlit as st

# Título e ícone da aba do navegador
st.set_page_config(page_title='Dashboard de carros usados', page_icon='🚗', layout='wide')


# Lê o CSV uma vez só e guarda em cache
@st.cache_data
def load_data():
    """Lê o CSV dos anúncios e cria a coluna de fabricante."""
    df =pd.read_csv('vehicles_us.csv')
    # Fabricante = primeira palavra do modelo ("ford f-150" -> "ford")
    df['manufacturer'] = df['model'].str.split().str[0]
    return df


car_data = load_data()

# Nomes amigáveis para os eixos dos gráficos
LABELS = {
    'odometer': 'Quilometragem (milhas)',
    'price': 'Preço (US$)',
    'condition': 'Estado de conservação',
    'count': 'Quantidade de anúncios',
}

# ---------- Barra lateral: filtros ----------
st.sidebar.header('Filtros')
fabricantes = sorted(car_data['manufacturer'].unique())
escolhidos = st.sidebar.multiselect('Fabricantes (vazio = todos)', fabricantes)
remover_extremos = st.sidebar.checkbox('Remover preços e quilometragens extremos (acima de 99%)')

dados = car_data

if remover_extremos:
    limite_preco = car_data['price'].quantile(0.99)
    limite_milhas = car_data['odometer'].quantile(0.99)
    preco_ok = dados['price'] <= limite_preco
    milhas_ok = dados['odometer'].isna() | (dados['odometer'] <= limite_milhas)
    dados = dados[preco_ok & milhas_ok]

if escolhidos:
    dados = dados[dados['manufacturer'].isin(escolhidos)]

# ---------- Cabeçalho ----------
st.header('🚗 Dashboard de anúncios de carros usados')
st.write('Explore os anúncios de venda de carros usados nos EUA: '
         'distribuição da quilometragem (em milhas) e relação entre '
         'quilometragem e preço.')

# ---------- Indicadores ----------
total = f'{len(dados):,}'.replace(',', '.')
preco_mediano = f'US$ {dados["price"].median():,.0f}'.replace(',', '.')
milhas_mediana = f'{dados["odometer"].median():,.0f} milhas'.replace(',', '.')

col1, col2, col3 = st.columns(3)
col1.metric('Anúncios selecionados', total)
col2.metric('Preço mediano', preco_mediano)
col3.metric('Quilometragem mediana', milhas_mediana)

st.divider()

# ---------- Gráfico 1: histograma (só com a caixa marcada) ----------
build_histogram = st.checkbox('Criar histograma da quilometragem (milhas)')

if build_histogram:
    st.write('Histograma da quilometragem (odometer, em milhas) dos anúncios')
    fig_hist = px.histogram(dados, x='odometer', nbins=50, labels=LABELS)
    st.plotly_chart(fig_hist)

# ---------- Gráfico 2: dispersão (só com a caixa marcada) ----------
build_scatter = st.checkbox('Criar gráfico de dispersão: preço vs. quilometragem (milhas)')

if build_scatter:
    st.write('Relação entre quilometragem e preço, por estado de conservação')
    fig_scatter = px.scatter(dados, x='odometer', y='price', color='condition',
                             opacity=0.5, labels=LABELS)
    st.plotly_chart(fig_scatter)

# ---------- Rodapé ----------
st.divider()
st.caption('Fonte: base de anúncios de carros usados nos EUA (vehicles_us.csv). '
           'Projeto do Sprint 5 da TripleTen.')
