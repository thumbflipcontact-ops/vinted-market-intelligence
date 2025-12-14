import streamlit as st
import pandas as pd
import os

st.set_page_config(layout="wide")
st.title("🎮 Vinted – Analyse Marché Jeux")

if not os.path.exists("vinted_games_automation.csv"):
    st.warning("Les données ne sont pas encore générées.")
    st.stop()

df = pd.read_csv("vinted_games_automation.csv")

st.metric("Produits analysés", len(df))
st.metric("Prix moyen (€)", round(df["prix"].mean(), 2))

st.subheader("🏆 Best-sellers & décisions automatisées")
st.dataframe(df, use_container_width=True)
