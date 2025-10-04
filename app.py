# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Load cleaned data
@st.cache_data
def load_data():
    return pd.read_csv("cleaned_metadata.csv")

df = load_data()

st.title("📊 CORD-19 Data Explorer")
st.write("Explore COVID-19 research metadata interactively.")

# Year range filter
year_min, year_max = int(df['year'].min()), int(df['year'].max())
year_range = st.slider("Select year range", year_min, year_max, (2020, 2021))
filtered = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

# Show data sample
st.subheader("Sample Data")
st.dataframe(filtered.head(10))

# Publications per year
st.subheader("Publications by Year")
year_counts = filtered['year'].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values, color="skyblue")
ax.set_title("Publications by Year")
st.pyplot(fig)

# Top journals
st.subheader("Top Journals")
top_journals = filtered['journal'].value_counts().head(10)
fig, ax = plt.subplots()
top_journals.plot(kind="barh", ax=ax, color="orange")
ax.set_title("Top Journals")
st.pyplot(fig)

# Word Cloud
st.subheader("Word Cloud of Paper Titles")
text = " ".join(filtered['title'].dropna())
wc = WordCloud(width=800, height=400, background_color="white").generate(text)
fig, ax = plt.subplots(figsize=(10,5))
ax.imshow(wc, interpolation="bilinear")
ax.axis("off")
st.pyplot(fig)

st.success("✅ Analysis complete!")
