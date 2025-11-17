import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

st.title("📚 CORD-19 Data Explorer")
st.write("A simple Streamlit app for exploring COVID-19 research papers")

@st.cache_data
def load():
    df = pd.read_csv("metadata.csv")
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='ignore')
    df['year'] = df['publish_time'].dt.year
    return df

df = load()

# Sidebar Filters
st.sidebar.header("Filters")
min_year, max_year = int(df['year'].min()), int(df['year'].max())
year_range = st.sidebar.slider("Select Year Range", min_year, max_year, (2020, 2021))

df_filt = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

st.subheader("Sample of Filtered Data")
st.dataframe(df_filt.head())

# Publications by Year
year_counts = df_filt['year'].value_counts().sort_index()

st.subheader("Publications by Year")
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values)
st.pyplot(fig)

# Top Journals
top_journals = df_filt['journal'].value_counts().head(10)

st.subheader("Top Journals")
fig2, ax2 = plt.subplots()
sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax2)
st.pyplot(fig2)

# Word Cloud
all_titles = " ".join(df_filt['title'].astype(str))

st.subheader("Word Cloud of Titles")
wc = WordCloud(width=800, height=400).generate(all_titles)
fig3, ax3 = plt.subplots(figsize=(12,6))
ax3.imshow(wc)
ax3.axis('off')
st.pyplot(fig3)
