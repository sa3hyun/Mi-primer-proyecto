import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv('pokemon.csv')

columna_tipo = df["tipo"].unique()
columna_pokemon = df["pokemon_name"].unique()
columna_subtipo = df["subtipo"].unique()
st.sidebar.selectbox("Selecciona tipo", columna_tipo)
st.sidebar.selectbox("Seleccionar subtipo", columna_subtipo)
st.sidebar.selectbox("Seleccionar pokemon", columna_pokemon)


