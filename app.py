import streamlit as st
import pandas as pd

df = pd.read_csv("data/players_table.csv")
st.title("Euroleague Statistics")
st.dataframe(df)