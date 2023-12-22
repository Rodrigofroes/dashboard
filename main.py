import streamlit as st
import pandas as pd 
import plotly.express as px


st.set_page_config(layout="wide")

st.write("""# Painel de Controle""")

df = pd.read_csv("indicadores.csv", sep=";", decimal=",")
df["data"] = pd.to_datetime(df["data"], errors="coerce")
df = df.sort_values("data")

df["Month"] = df["data"].apply(lambda x: str(x.month) + "/" + str(x.year))
month = st.sidebar.selectbox("Mês", df["Month"].unique())

df_filter = df[df["Month"] == month]
df_filter

col1, col2 = st.columns(2)
col3, col4, col5 = st.columns(3)

fig_date = px.bar(df_filter, x="data", y="unidades", color="atividades", title="Unidades por dia")
col1.plotly_chart(fig_date, use_container_width=True)

fig_kind = px.pie(df_filter, values="unidades", names="atividades", title="teste")
col2.plotly_chart(fig_kind, use_container_width=True)