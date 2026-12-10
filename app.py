import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Ames Housing Price Prediction")

st.write("This project uses housing data from Ames, Iowa, from 2006 to 2010.")

url = "https://vincentarelbundock.github.io/Rdatasets/csv/openintro/ames.csv"
df = pd.read_csv(url, index_col=0)

fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(df["price"], bins=30, color="steelblue", edgecolor="white")
ax.set_xlabel("Sale price (USD)")
ax.set_ylabel("Number of sales")
ax.set_title("Distribution of Sale Prices in Ames")

st.pyplot(fig)
