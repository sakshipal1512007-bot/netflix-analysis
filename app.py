
import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("netflix_titles.csv")

st.title("Netflix Data Analysis")

st.subheader("Movies vs TV Shows")
sns.countplot(x="type", data=df)
st.pyplot()

st.subheader("Top 10 Countries with Netflix Content")
top_countries = df['country'].value_counts().head(10)
sns.barplot(x=top_countries.values, y=top_countries.index)
st.pyplot()

st.subheader("Release Trend Over Years")
df['release_year'].value_counts().sort_index().plot(kind='line')
st.pyplot()
