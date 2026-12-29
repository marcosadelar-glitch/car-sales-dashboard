# Dashboard de anúncios de carros usados

Aplicativo web que permite explorar uma base de **51.525 anúncios de carros usados nos EUA**, com gráficos interativos.

**🔗 Acesse o app:** https://car-sales-dashboard-gccm.onrender.com

> O app está hospedado no plano gratuito do Render. Se ele estiver "dormindo", a primeira abertura pode levar de 30 a 60 segundos.

## O que o app oferece

- **Histograma da quilometragem (em milhas):** mostra como os carros anunciados se distribuem pelo uso.
- **Gráfico de dispersão preço × quilometragem:** mostra a relação entre o uso do carro e o preço, com as cores indicando o estado de conservação.
- **Caixas de seleção** para exibir ou esconder cada gráfico.
- **Filtros na barra lateral:** escolha um ou mais fabricantes e, se quiser, remova os preços e as quilometragens extremos (acima do percentil 99).
- **Indicadores no topo:** quantidade de anúncios selecionados, preço mediano e quilometragem mediana, que mudam conforme os filtros.

## Estrutura do projeto

- `app.py`: o aplicativo Streamlit.
- `notebooks/EDA.ipynb`: a análise exploratória dos dados.
- `vehicles_us.csv`: a base de anúncios.
- `requirements.txt`: as bibliotecas necessárias.
- `.streamlit/config.toml`: a configuração para o Render.

## Tecnologias

Python, pandas, Plotly Express, Streamlit e Render.

## Como rodar localmente

```bash
python -m venv vehicles_env
vehicles_env\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Depois, abra `http://localhost:10000` no navegador.
