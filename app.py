import pandas as pd
import plotly.express as px
import streamlit as st

# Lê a base de dados
car_data = pd.read_csv('vehicles_us.csv')

st.header('Dashboard de anúncios de carros usados')
st.write('Explore os anúncios de venda de carros usados nos EUA: '
         'distribuição da quilometragem (em milhas) e relação entre '
         'quilometragem e preço.')

# Caixa de seleção: histograma
build_histogram = st.checkbox('Criar histograma da quilometragem (milhas)')

if build_histogram:
    st.write('Histograma da quilometragem (odometer, em milhas) dos anúncios')
    fig_hist = px.histogram(car_data, x='odometer', nbins=50)
    st.plotly_chart(fig_hist)

# Caixa de seleção: gráfico de dispersão
build_scatter = st.checkbox('Criar gráfico de dispersão: preço vs. quilometragem (milhas)')

if build_scatter:
    st.write('Relação entre quilometragem e preço, por estado de conservação')
    fig_scatter = px.scatter(car_data, x='odometer', y='price',
                             color='condition', opacity=0.5)
    st.plotly_chart(fig_scatter)
